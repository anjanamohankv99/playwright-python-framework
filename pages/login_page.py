from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from utils.logger import get_logger
log = get_logger(__name__)


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.locator("[data-test='username']")
        self.password_input = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")
        self.error_message = page.locator("[data-test='error']")

    def login(self, username: str, password: str):
        log.info("Logging in as user: %s", username)
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def verify_error(self, expected_text: str):
        expect(self.error_message).to_contain_text(expected_text)