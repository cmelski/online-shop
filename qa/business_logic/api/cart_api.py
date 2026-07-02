
from pydantic import BaseModel
from qa.core.utils.logging_utils import get_logger

logger = get_logger(__name__)


class CartAPI:

    def __init__(self, api_client, api_details):
        self.api_client = api_client
        self.api_details = api_details

    def add_product_to_cart(self, data):
        endpoint = self.api_details['add_to_cart_endpoint']['path']
        expected_status_code = self.api_details['add_to_cart_endpoint']['expected_status_code']
        expected_response_time = self.api_details['add_to_cart_endpoint']['expected_response_time']
        method = self.api_details['add_to_cart_endpoint']['method']
        response = self.api_client.call_api_with_retry(endpoint, method,
                                                       json=data)
        return {
            "response": response,
            "expected_status_code": expected_status_code,
            "expected_response_time": expected_response_time
        }

class AddToCartModel(BaseModel):
    cartCount: int
    success: bool
