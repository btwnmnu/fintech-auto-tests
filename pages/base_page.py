from playwright.sync_api import Page, Locator
from config import BASE_URL

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = BASE_URL

    def open(self, path: str = ""):
        self.page.goto(f"{self.base_url}{path}")

    def find(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def find_by_testid(self, test_id: str) -> Locator:
        return self.page.get_by_test_id(test_id)

    def wait_for_load_state(self):
        self.page.wait_for_load_state("networkidle")