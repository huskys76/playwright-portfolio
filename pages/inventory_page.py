from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.items = page.locator(".inventory_item")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.sort_dropdown = page.locator(".product_sort_container")
        self.add_buttons = page.locator("[data-test^='add-to-cart']")
        self.remove_buttons = page.locator("[data-test^='remove']")
        self.prices = page.locator(".inventory_item_price")
        self.names = page.locator(".inventory_item_name")

    def sort_by(self, option: str):
        self.sort_dropdown.select_option(option)

    def get_prices(self) -> list[float]:
        texts = self.prices.all_text_contents()
        return [float(t.replace("$", "")) for t in texts]

    def get_names(self) -> list[str]:
        return self.names.all_text_contents()

    def add_first_item_to_cart(self):
        self.add_buttons.first.click()