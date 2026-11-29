import pytest
from config.settings import Settings
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from api.booking_client import BookingClient
from utils.data_generator import build_booking_payload


@pytest.fixture(scope="session")
def settings():
    return Settings


@pytest.fixture(scope="session")
def base_url(settings):
    # pytest-playwright uses this, so page.goto("/") works
    return settings.UI_BASE_URL


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
    }

@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


@pytest.fixture
def logged_in(login_page, inventory_page, settings) -> InventoryPage:
    login_page.open("/")
    login_page.login(settings.UI_USERNAME, settings.UI_PASSWORD)
    inventory_page.verify_loaded()
    return inventory_page

@pytest.fixture(scope="session")
def api_context(playwright, settings):
    context = playwright.request.new_context(
        base_url=settings.API_BASE_URL,
        extra_http_headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    yield context
    context.dispose()


@pytest.fixture(scope="session")
def booking_client(api_context, settings) -> BookingClient:
    client = BookingClient(api_context)
    client.authenticate(settings.API_USERNAME, settings.API_PASSWORD)
    return client


@pytest.fixture
def created_booking(booking_client):
    payload = build_booking_payload()
    response = booking_client.create_booking(payload)
    assert response.status == 200, response.text()
    booking_id = response.json()["bookingid"]
    yield {"id": booking_id, "payload": payload}
    booking_client.delete_booking(booking_id)  # cleanup after the test