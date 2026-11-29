import pytest


@pytest.mark.smoke
@pytest.mark.ui
def test_valid_login(login_page, inventory_page, settings):
    login_page.open("/")
    login_page.login(settings.UI_USERNAME, settings.UI_PASSWORD)
    inventory_page.verify_loaded()
    assert inventory_page.get_product_count() > 0


@pytest.mark.regression
@pytest.mark.ui
def test_invalid_password(login_page, settings):
    login_page.open("/")
    login_page.login(settings.UI_USERNAME, "wrong_password")
    login_page.verify_error("Username and password do not match")


@pytest.mark.regression
@pytest.mark.ui
def test_locked_out_user(login_page):
    login_page.open("/")
    login_page.login("locked_out_user", "secret_sauce")
    login_page.verify_error("this user has been locked out")