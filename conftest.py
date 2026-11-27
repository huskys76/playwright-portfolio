import pytest
from playwright.sync_api import Page, Playwright

from api.booking_api import BookingApi
from data.api_data import ADMIN, API_BASE_URL, build_booking
from data.users import STANDARD_USER
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(**STANDARD_USER)
    return InventoryPage(page)


@pytest.fixture(scope="session")
def api_context(playwright: Playwright):
    context = playwright.request.new_context(
        base_url=API_BASE_URL,
        extra_http_headers={"Accept": "application/json"},
    )
    yield context
    context.dispose()


@pytest.fixture(scope="session")
def booking_api(api_context) -> BookingApi:
    return BookingApi(api_context)


@pytest.fixture(scope="session")
def token(booking_api: BookingApi) -> str:
    response = booking_api.create_token(**ADMIN)
    return response.json()["token"]


@pytest.fixture
def created_booking(booking_api: BookingApi, token: str):
    response = booking_api.create_booking(build_booking())
    dane = response.json()
    yield dane
    booking_api.delete_booking(dane["bookingid"], token)