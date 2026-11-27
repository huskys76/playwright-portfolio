from playwright.sync_api import Page, Locator


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator("[data-test='firstName']")
        self.last_name = page.locator("[data-test='lastName']")
        self.postal_code = page.locator("[data-test='postalCode']")
        self.continue_button = page.locator("[data-test='continue']")
        self.finish_button = page.locator("[data-test='finish']")
        self.error_message = page.locator("[data-test='error']")
        self.subtotal_label = page.locator(".summary_subtotal_label")
        self.tax_label = page.locator(".summary_tax_label")
        self.total_label = page.locator(".summary_total_label")
        self.complete_header = page.locator(".complete-header")

    def fill_form(self, first_name: str, last_name: str, postal_code: str):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
        self.continue_button.click()

    def _read_amount(self, label: Locator) -> float:
        return float(label.inner_text().split("$")[1])

    def get_subtotal(self) -> float:
        return self._read_amount(self.subtotal_label)

    def get_tax(self) -> float:
        return self._read_amount(self.tax_label)

    def get_total(self) -> float:
        return self._read_amount(self.total_label)