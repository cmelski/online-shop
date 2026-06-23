from qa.business_logic.pages.product_page import ProductPage
from playwright.sync_api import expect


class AddToCartFlow:

    def __init__(self, page):
        self.page = page

    def add_to_cart(self):
        product_page = ProductPage(self.page)
        product_count = product_page.get_product_count_from_search()
        for i in range(product_count):
            product_page.click_add_to_cart(i)
        expect(product_page.cart_icon).to_have_text(str(product_count))
        cart_icon_count = product_page.get_cart_count_text_as_int()
        return product_count, cart_icon_count

