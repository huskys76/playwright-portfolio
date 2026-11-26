import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    return InventoryPage(page)


@pytest.mark.smoke
def test_lista_ma_6_produktow(inventory_page: InventoryPage):
    expect(inventory_page.items).to_have_count(6)


@pytest.mark.regression
def test_sortowanie_cena_rosnaco(inventory_page: InventoryPage):
    inventory_page.sort_by("lohi")
    prices = inventory_page.get_prices()
    assert prices == sorted(prices)


@pytest.mark.regression
def test_sortowanie_cena_malejaco(inventory_page: InventoryPage):
    inventory_page.sort_by("hilo")
    prices = inventory_page.get_prices()
    assert prices == sorted(prices, reverse=True)


@pytest.mark.regression
def test_sortowanie_nazwa_az(inventory_page: InventoryPage):
    inventory_page.sort_by("az")
    names = inventory_page.get_names()
    assert names == sorted(names)


@pytest.mark.regression
def test_sortowanie_nazwa_za(inventory_page: InventoryPage):
    inventory_page.sort_by("za")
    names = inventory_page.get_names()
    assert names == sorted(names, reverse=True)


@pytest.mark.smoke
def test_dodanie_produktu_do_koszyka(inventory_page: InventoryPage):
    inventory_page.add_first_item_to_cart()
    expect(inventory_page.cart_badge).to_have_text("1")


@pytest.mark.regression
def test_usuniecie_produktu_z_koszyka(inventory_page: InventoryPage):
    inventory_page.add_first_item_to_cart()
    inventory_page.remove_buttons.first.click()
    expect(inventory_page.cart_badge).to_have_count(0)