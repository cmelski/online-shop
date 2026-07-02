import json

import pytest
from qa.business_logic.api.api_common_steps import search_for_product_api
from qa.business_logic.api.api_assertions import api_assert
import logging

logger = logging.getLogger(__name__)


def get_valid_search_strings():
    with open('qa/tests/data/products.json', "r") as f:
        data = json.load(f)
    product_search_strings = data['product_search_string']
    return product_search_strings


@pytest.mark.smoke
@pytest.mark.product_search_api
@pytest.mark.parametrize('search_strings', get_valid_search_strings())
def test_product_search_api(reset_db, load_products, product_api_client, search_strings):
    products = load_products['products']
    search_param = search_strings
    response = search_for_product_api(search_param, product_api_client)
    print(response['response'].json())
    print(response['response'].elapsed.total_seconds())
    # assertions
    api_assert(response)
    # assert search string is in the results returned from api
    for product in response['response'].json():
        assert (search_param.lower() in product['description'].lower()
                or search_param.lower() in product['name'].lower())
    # count the string matches in the products loaded:
    product_count = sum(
        search_param.lower() in product["name"].lower()
        or search_param.lower() in product["description"].lower()
        for product in products
    )
    # count of results returned by api product search
    api_count = len(response['response'].json())

    assert product_count == api_count
    logger.info(f'Product count: {product_count} matches API resoonse count: {api_count}'
                f' for search string: {search_param}')


@pytest.mark.smoke
@pytest.mark.product_search_api_no_param
def test_product_search_api_no_param(reset_db, load_products, product_api_client):
    # count the number of products loaded; empty search param should return all products
    product_count = len(load_products['products'])
    search_param = ''
    response = search_for_product_api(search_param, product_api_client)
    # count of results returned by api product search
    api_count = len(response.json())

    assert product_count == api_count
