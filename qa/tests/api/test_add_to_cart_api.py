
import pytest

from qa.tests.api.api_common_steps.api_common_steps import search_for_product_api

import logging
logger = logging.getLogger(__name__)

@pytest.mark.smoke
@pytest.mark.add_to_cart_api
def test_add_to_cart_api(reset_db, load_products, product_api_client):
    search_param = load_products['product_search_string'][0]
    search_response = search_for_product_api(search_param, product_api_client)
    assert search_response.status_code == 200
    search_results = search_response.json()
    post_response = None
    for result in search_results:
        data = {
            "productId": result["id"],
            "quantity": 1
        }
        print(data)
        post_response = product_api_client.add_product_to_cart(data=data)
        assert post_response.status_code == 200
        print(post_response.json())

    assert len(search_results) == post_response.json()['cartCount']
    assert post_response.json()['success'] is True


