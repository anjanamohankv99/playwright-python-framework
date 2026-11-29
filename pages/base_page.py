from playwright.sync_api import Page
from utils.logger import get_logger

log = get_logger(__name__)


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, path: str = "/"):
        log.info("Opening page: %s", path)
        self.page.goto(path)

    def get_title(self) -> str:
        return self.page.title()