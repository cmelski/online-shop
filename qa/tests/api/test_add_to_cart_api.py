
import pytest
from qa.business_logic.api.api_assertions import api_assert
from qa.business_logic.api.api_common_steps import search_for_product_api, add_to_cart_api

import logging
logger = logging.getLogger(__name__)

@pytest.mark.smoke
@pytest.mark.add_to_cart_api
def test_add_to_cart_api(reset_db, load_products, product_api_client, cart_api_client):
    search_param = load_products['product_search_string'][0]
    search_response = search_for_product_api(search_param, product_api_client)
    api_assert(search_response)
    search_results = search_response['response'].json()
    add_to_cart_response = add_to_cart_api(search_results, cart_api_client)
    api_assert(add_to_cart_response)
    print(add_to_cart_response['response'].json())

    assert len(search_results) == add_to_cart_response['response'].json()['cartCount']
    assert add_to_cart_response['response'].json()['success'] is True


