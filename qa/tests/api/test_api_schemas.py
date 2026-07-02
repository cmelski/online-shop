import pytest
from qa.business_logic.api.product_api import ProductSearchModel, AddToCartModel
from qa.business_logic.api.api_common_steps import search_for_product_api, add_to_cart_api
from qa.core.utils.common_utils import validate_response


@pytest.mark.smoke
@pytest.mark.product_search_api_schema
def test_product_search_api_response_schema(reset_db, product_api_client, load_products):
    products = load_products['products']
    product_to_search = products[0]['name']
    search_for_product_response = search_for_product_api(product_to_search, product_api_client)
    # exact product match will produce 1 search result so model needs to check the response
    # at index 0
    validate_response(ProductSearchModel, search_for_product_response['response'].json()[0])
    print(search_for_product_response['response'].json())

@pytest.mark.smoke
@pytest.mark.add_to_cart_api_schema
def test_add_to_cart_api_response_schema(reset_db, product_api_client, cart_api_client,
                                         load_products):
    products = load_products['products']
    product_to_search = products[0]['name']
    search_product_response = search_for_product_api(product_to_search, product_api_client)
    print(search_product_response['response'].json())
    add_to_cart_response = add_to_cart_api(search_product_response['response'].json(),
                                           cart_api_client)
    validate_response(AddToCartModel, add_to_cart_response['response'].json())
    print(add_to_cart_response['response'].json())
