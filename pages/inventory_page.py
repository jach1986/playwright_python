from pages.base_page import BasePage


class InventoryPage(BasePage):
    # def __init__(self, page):
    #     self.page = page

    URL = "/inventory.html"

    @property
    def title(self):
        return self.page.get_by_text("Products")

    @property
    def cart_badge(self):
        return self.page.get_by_test_id("shopping-cart-badge")

    def sort_by(self, option_value):
        """Sorts products dependind on user's choice"""
        self.page.get_by_role("combobox", name="Sort products").select_option(option_value)
        return self

    def add_item(self, product_name):
        """Adds items to cart"""
        card = self.page.get_by_test_id("inventory-item").filter(has_text=product_name)
        card.get_by_role("button", name="Add to cart").click()
        return self

    @staticmethod
    def parse_price(price_to_convert):
        # Don't use self.page: Only clean up text and give back a number
        # It does not need the web browser, that's why it does not receive page
        return float(price_to_convert.replace("$", "").strip())
    
    def get_prices(self):
        """Returns formated prices without $ and float type"""
        raw_prices = self.page.get_by_test_id("inventory-item-price").all_inner_texts()
        return [self.parse_price(text) for text in raw_prices]

    def open_cart(self):
        self.page.get_by_test_id("shopping-cart-link").click()

    





