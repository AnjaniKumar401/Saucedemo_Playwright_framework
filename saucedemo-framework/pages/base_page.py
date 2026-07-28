"""
BasePage — every Page Object inherits from this.
Centralizes common Playwright interactions so individual page classes
stay focused purely on locators + business actions, not low-level
Playwright syntax repeated everywhere.
"""
from playwright.sync_api import Page, expect
from utils.logger import get_logger

logger = get_logger(__name__)


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # ---------- Navigation ----------
    def goto(self, path: str = ""):
        url = f"{self.page.url.rstrip('/')}{path}" if path else self.page.url
        logger.info(f"Navigating to: {path or self.page.url}")
        self.page.goto(path) if path.startswith("http") else self.page.goto(path or "/")

    # ---------- Actions ----------
    def click(self, locator: str, timeout: int = 10000):
        logger.info(f"Clicking: {locator}")
        self.page.locator(locator).click(timeout=timeout)

    def fill(self, locator: str, value: str, timeout: int = 10000):
        logger.info(f"Filling '{locator}' with: {'*' * len(value) if value else '<empty>'}")
        self.page.locator(locator).fill(value, timeout=timeout)

    def select_option(self, locator: str, value: str):
        logger.info(f"Selecting option '{value}' on: {locator}")
        self.page.locator(locator).select_option(value)

    # ---------- Reads ----------
    def get_text(self, locator: str) -> str:
        return self.page.locator(locator).inner_text()

    def get_all_texts(self, locator: str) -> list:
        return self.page.locator(locator).all_inner_texts()

    def is_visible(self, locator: str) -> bool:
        return self.page.locator(locator).is_visible()

    def count(self, locator: str) -> int:
        return self.page.locator(locator).count()

    # ---------- Waits / Assertions ----------
    def wait_for_visible(self, locator: str, timeout: int = 10000):
        expect(self.page.locator(locator)).to_be_visible(timeout=timeout)

    def wait_for_url_contains(self, fragment: str, timeout: int = 10000):
        expect(self.page).to_have_url(lambda url: fragment in url, timeout=timeout) \
            if False else self.page.wait_for_url(f"**{fragment}**", timeout=timeout)

    def take_screenshot(self, name: str):
        path = f"reports/screenshots/{name}.png"
        self.page.screenshot(path=path, full_page=True)
        logger.info(f"Screenshot saved: {path}")
        return path
