import pytest

from qa.business_logic.flows.search_product_flow import SearchProductFlow
from qa.business_logic.flows.add_to_cart_flow import AddToCartFlow
from qa.business_logic.pages.product_page import ProductPage
from qa.core.utils.logging_utils import get_logger

logger = get_logger(__name__)


@pytest.mark.smoke
@pytest.mark.add_to_cart_ui
def test_add_to_cart_ui(reset_db, page_instance, load_products):
    search_param = load_products['product_search_string'][0]
    search_product_flow = SearchProductFlow(page_instance)
    products = search_product_flow.search_for_product(search_param, load_products)
    print(products)
    add_to_cart_flow = AddToCartFlow(page_instance)
    product_count, cart_count = add_to_cart_flow.add_to_cart()
    assert product_count == cart_count
    logger.info(f'Products from search: {product_count} / Cart Count: {cart_count}')

