import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_poprawne_logowanie(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(inventory_page.title).to_have_text("Products")


@pytest.mark.regression
@pytest.mark.parametrize(
    "username, password, oczekiwany_blad",
    [
        ("standard_user", "zle_haslo", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
        ("locked_out_user", "secret_sauce", "locked out"),
    ],
)
def test_logowanie_negatywne(page: Page, username, password, oczekiwany_blad):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login(username, password)

    expect(login_page.error_message).to_contain_text(oczekiwany_blad)
    expect(page).to_have_url("https://www.saucedemo.com/")