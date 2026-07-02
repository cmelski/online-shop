

from pydantic import BaseModel
from qa.core.utils.logging_utils import get_logger

logger = get_logger(__name__)


class ProductAPI:

    def __init__(self, api_client, api_details):
        self.api_client = api_client
        self.api_details = api_details

    def search_for_products(self, params):
        endpoint = self.api_details['search_products_endpoint']['path']
        expected_status_code = self.api_details['search_products_endpoint']['expected_status_code']
        expected_response_time = self.api_details['search_products_endpoint']['expected_response_time']
        method = self.api_details['search_products_endpoint']['method']
        response = self.api_client.call_api_with_retry(endpoint, method,
                                                       params=params)
        return {
            "response": response,
            "expected_status_code": expected_status_code,
            "expected_response_time": expected_response_time
        }


class ProductSearchModel(BaseModel):
    id: int
    name: str
    description: str
    price: float
    status: str

class AddToCartModel(BaseModel):
    cartCount: int
    success: bool

