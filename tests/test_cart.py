import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.smoke
def test_produkt_widoczny_w_koszyku(page: Page, inventory_page: InventoryPage):
    nazwa = inventory_page.names.first.inner_text()
    inventory_page.add_first_item_to_cart()
    inventory_page.cart_link.click()

    cart_page = CartPage(page)
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    expect(cart_page.items).to_have_count(1)
    expect(cart_page.item_names).to_have_text(nazwa)


@pytest.mark.regression
def test_usuniecie_produktu_w_koszyku(page: Page, inventory_page: InventoryPage):
    inventory_page.add_first_item_to_cart()
    inventory_page.cart_link.click()

    cart_page = CartPage(page)
    cart_page.remove_buttons.first.click()
    expect(cart_page.items).to_have_count(0)


@pytest.mark.regression
def test_kontynuuj_zakupy(page: Page, inventory_page: InventoryPage):
    inventory_page.cart_link.click()

    cart_page = CartPage(page)
    cart_page.continue_shopping_button.click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")