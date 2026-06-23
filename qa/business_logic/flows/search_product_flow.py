from qa.business_logic.pages.product_page import ProductPage
from playwright.sync_api import expect


class SearchProductFlow:

    def __init__(self, page):
        self.page = page

    def search_for_product(self, search_text, test_data):
        product_page = ProductPage(self.page)
        product_page.enter_search_text(search_text)
        product_page.click_search()
        if test_data['invalid_product_search_string'] == search_text:
            expect(product_page.products_from_search).to_have_count(0)
        else:
            expect(product_page.products_from_search).not_to_have_count(0)

        # get product details from search
        return product_page.get_product_details_from_search()
