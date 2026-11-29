from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page_title = page.locator("[data-test='title']")
        self.item_names = page.locator("[data-test='inventory-item-name']")
        self.checkout_button = page.locator("[data-test='checkout']")

    def verify_loaded(self):
        expect(self.page_title).to_have_text("Your Cart")

    def get_item_names(self) -> list[str]:
        self.verify_loaded()  # wait until we are really on the cart page
        return self.item_names.all_inner_texts()

    def proceed_to_checkout(self):
        self.checkout_button.click()