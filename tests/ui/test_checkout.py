import pytest
from utils.data_loader import load_json

DATA = load_json("checkout_data.json")


@pytest.mark.regression
@pytest.mark.ui
@pytest.mark.parametrize(
    "products", DATA["product_sets"], ids=lambda p: f"{len(p)}-items"
)
def test_checkout_multiple_products(
    logged_in, cart_page, checkout_page, products
):
    customer = DATA["customer"]

    for product in products:
        logged_in.add_product_to_cart(product)
    logged_in.verify_cart_count(len(products))

    logged_in.open_cart()
    assert sorted(cart_page.get_item_names()) == sorted(products)

    cart_page.proceed_to_checkout()
    checkout_page.fill_customer_details(
        customer["first_name"], customer["last_name"], customer["postal_code"]
    )
    checkout_page.finish_order()
    checkout_page.verify_order_confirmed(DATA["confirmation_message"])


@pytest.mark.regression
@pytest.mark.ui
def test_checkout_without_first_name(logged_in, cart_page, checkout_page):
    logged_in.add_product_to_cart("Sauce Labs Backpack")
    logged_in.open_cart()
    cart_page.proceed_to_checkout()
    checkout_page.fill_customer_details("", "Smith", "400001")
    checkout_page.verify_error("First Name is required")