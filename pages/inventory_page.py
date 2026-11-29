from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page_title = page.locator("[data-test='title']")
        self.product_items = page.locator("[data-test='inventory-item']")
        self.cart_link = page.locator("[data-test='shopping-cart-link']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")

    def verify_loaded(self):
        expect(self.page_title).to_have_text("Products")

    def get_product_count(self) -> int:
        return self.product_items.count()

    def add_product_to_cart(self, product_name: str):
        slug = product_name.lower().replace(" ", "-")
        self.page.locator(f"[data-test='add-to-cart-{slug}']").click()

    def verify_cart_count(self, expected: int):
        expect(self.cart_badge).to_have_text(str(expected))

    def open_cart(self):
        self.cart_link.click()