from playwright.sync_api import expect
from pages.base_page import BasePage


class WalletPage(BasePage):

    def open_create_modal(self):
        self.find_by_testid("nav-add-wallet").click()
        expect(self.find_by_testid("cw-currency-list")).to_be_visible()

    def select_currency(self, currency: str):
        self.find_by_testid(f"option-{currency}").click()

    def submit_creation(self):
        self.find_by_testid("cw-btn-submit").click()

    def verify_wallet_exists(self, currency: str):
        expect(self.find_by_testid(f"sidebar-item-{currency}")).to_be_visible()