import pytest

from qa.business_logic.flows.search_product_flow import SearchProductFlow
from qa.business_logic.pages.product_page import ProductPage
from qa.core.utils.logging_utils import get_logger

logger = get_logger(__name__)


@pytest.mark.smoke
@pytest.mark.product_search_ui
def test_product_search_ui(reset_db, page_instance, load_products):
    search_param = load_products['product_search_string'][0]
    search_product_flow = SearchProductFlow(page_instance)
    products = search_product_flow.search_for_product(search_param, load_products)
    print(products)
    for product in products:
        assert (search_param in product['product_name'].lower() or
                search_param in product['product_desc'].lower())

@pytest.mark.smoke
@pytest.mark.product_search_ui_exact_match
def test_product_search_ui_exact_match(reset_db, page_instance, load_products):
    print(load_products)
    search_product_flow = SearchProductFlow(page_instance)
    searchable_products = load_products['products']
    for product in searchable_products:
        product_name = product['name']
        products = search_product_flow.search_for_product(product_name, load_products)
        products_returned_count = len(products)
        assert products_returned_count == 1
        logger.info(f'Exact product name searched: {product_name} / '
                    f'# of search results: {products_returned_count}')

@pytest.mark.smoke
@pytest.mark.product_search_ui_all_products
def test_product_search_ui_all_products(reset_db, page_instance, load_products):
    print(load_products)
    search_product_flow = SearchProductFlow(page_instance)
    searchable_products = load_products['products']
    searchable_products_count = len(searchable_products)
    search_text = ''
    products = search_product_flow.search_for_product(search_text, load_products)
    products_returned_count = len(products)
    assert products_returned_count == searchable_products_count
    logger.info('All products returned as expected using an empty search string')

@pytest.mark.smoke
@pytest.mark.product_search_ui_no_results
def test_product_search_ui_no_results(reset_db, page_instance, load_products):
    search_param = load_products['invalid_product_search_string']
    search_product_flow = SearchProductFlow(page_instance)
    products = search_product_flow.search_for_product(search_param, load_products)
    products_returned_count = len(products)
    assert products_returned_count == 0
    logger.info('Search result is empty as expected')
