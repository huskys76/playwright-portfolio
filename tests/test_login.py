import pytest
from playwright.sync_api import Page, expect

from data.users import STANDARD_USER, LOCKED_USER
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_poprawne_logowanie(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login(**STANDARD_USER)

    expect(page).to_have_url("/inventory.html")
    expect(inventory_page.title).to_have_text("Products")


@pytest.mark.regression
@pytest.mark.parametrize(
    "username, password, oczekiwany_blad",
    [
        (STANDARD_USER["username"], "zle_haslo", "Username and password do not match"),
        ("", STANDARD_USER["password"], "Username is required"),
        (STANDARD_USER["username"], "", "Password is required"),
        (LOCKED_USER["username"], LOCKED_USER["password"], "locked out"),
    ],
)
def test_logowanie_negatywne(page: Page, username, password, oczekiwany_blad):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login(username, password)

    expect(login_page.error_message).to_contain_text(oczekiwany_blad)
    expect(page).to_have_url("/")