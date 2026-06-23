from qa.core.ui.ui_actions import UIActions


class ProductPage:

    def __init__(self, page):
        self.page = page
        self.ui_actions = UIActions(page)
        self.page_heading = page.locator('h1')
        self.search_input = page.locator('#searchBox')
        self.search_button = page.get_by_role("button", name="Search")
        self.products_from_search = page.locator('.product')
        self.cart_icon = page.locator('#cartCount')


    def enter_search_text(self, text):
        self.ui_actions.enter_text(self.search_input, text)

    def click_search(self):
        self.ui_actions.click_element(self.search_button)

    def click_add_to_cart(self, index):
        add_to_cart_button = self.products_from_search.nth(index).locator('button')
        self.ui_actions.click_element(add_to_cart_button)

    def get_product_count_from_search(self):
        product_count = self.ui_actions.get_element_count(self.products_from_search)
        return product_count

    def get_product_details_from_search(self):
        product_search_details = []

        product_count = self.get_product_count_from_search()

        print(f'product count: {product_count}')

        for i in range(product_count):
            product = self.products_from_search.nth(i)

            product_name = product.locator('h3').inner_text()
            product_desc = product.locator('p').nth(0).inner_text()
            product_price = product.locator('p').nth(1).inner_text()

            product_search_details.append({
                'product_name': product_name,
                'product_desc': product_desc,
                'product_price': product_price
            })

        return product_search_details

    def get_cart_count_text_as_int(self):
        return int(self.ui_actions.get_element_inner_text(self.cart_icon))
