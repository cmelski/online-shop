import pytest
from qa.business_logic.api.product_api import ProductSearchModel, AddToCartModel
from qa.core.utils.common_utils import validate_response


@pytest.mark.smoke
@pytest.mark.product_search_api_schema
def test_product_search_api_response_schema(reset_db, product_api_client, load_products):
    products = load_products['products']
    product_to_search = products[0]['name']
    params = {
        'search': product_to_search
    }

    response = product_api_client.search_for_products(params=params)

    # exact product match will produce 1 search result so model needs to check the response
    # at index 0
    validate_response(ProductSearchModel, response.json()[0])
    print(response.json())

@pytest.mark.smoke
@pytest.mark.add_to_cart_api_schema
def test_add_to_cart_api_response_schema(reset_db, product_api_client, load_products):
    products = load_products['products']
    product_to_search = products[0]['name']
    params = {
        'search': product_to_search
    }

    response = product_api_client.search_for_products(params=params)
    print(response.json())
    data = {
        "productId": response.json()[0]["id"],
        "quantity": 1
    }
    post_response = product_api_client.add_product_to_cart(data=data)

    validate_response(AddToCartModel, post_response.json())
    print(response.json())
