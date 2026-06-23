

from pydantic import BaseModel
from qa.core.utils.logging_utils import get_logger

logger = get_logger(__name__)


class ProductAPI:

    def __init__(self, api_client, endpoints):
        self.api_client = api_client
        self.search_products_endpoint = endpoints['search_products_endpoint']
        self.add_to_cart_endpoint = endpoints['add_to_cart_endpoint']

    def search_for_products(self, params):
        response = self.api_client.call_api_with_retry(self.search_products_endpoint, 'GET',
                                                       params=params)
        return response

    def add_product_to_cart(self, data):
        response = self.api_client.call_api_with_retry(self.add_to_cart_endpoint, 'POST',
                                                       json=data)
        return response


class ProductSearchModel(BaseModel):
    id: int
    name: str
    description: str
    price: float
    status: str

class AddToCartModel(BaseModel):
    cartCount: int
    success: bool

