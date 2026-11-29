import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
@pytest.mark.ui
def test_home_page_loads(page: Page):
    page.goto("/")
    expect(page).to_have_title("Swag Labs")
    page.wait_for_timeout(5000)