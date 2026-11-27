import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.fixture
def checkout_page(page: Page, inventory_page: InventoryPage) -> CheckoutPage:
    inventory_page.add_first_item_to_cart()
    inventory_page.cart_link.click()
    CartPage(page).checkout_button.click()
    return CheckoutPage(page)


@pytest.mark.smoke
def test_pelny_zakup(page: Page, checkout_page: CheckoutPage):
    checkout_page.fill_form("Jan", "Kowalski", "10-100")
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")

    checkout_page.finish_button.click()
    expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")


@pytest.mark.regression
@pytest.mark.parametrize(
    "imie, nazwisko, kod, oczekiwany_blad",
    [
        ("", "Kowalski", "10-100", "First Name is required"),
        ("Jan", "", "10-100", "Last Name is required"),
        ("Jan", "Kowalski", "", "Postal Code is required"),
    ],
)
def test_walidacja_formularza(
    page: Page, checkout_page: CheckoutPage, imie, nazwisko, kod, oczekiwany_blad
):
    checkout_page.fill_form(imie, nazwisko, kod)

    expect(checkout_page.error_message).to_contain_text(oczekiwany_blad)
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")


@pytest.mark.regression
def test_suma_w_podsumowaniu(checkout_page: CheckoutPage):
    checkout_page.fill_form("Jan", "Kowalski", "10-100")

    suma = checkout_page.get_subtotal() + checkout_page.get_tax()
    assert round(suma, 2) == checkout_page.get_total()