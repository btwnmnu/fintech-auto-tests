from playwright.sync_api import expect
from pages.base_page import BasePage


class DashboardPage(BasePage):
    def get_user_name(self):
        return self.find_by_testid("user-name").text_content()

    def get_total_income(self):
        return self.find_by_testid("total-income-value").text_content()

    def wait_for_load(self):
        expect(self.page.locator("#app-loader")).to_be_hidden(timeout=15000)
        expect(self.find_by_testid("nav-dashboard")).to_be_visible(timeout=15000)

    def get_wallet_balance(self, currency: str) -> str:
        wallet_item = self.find_by_testid(f"sidebar-item-{currency}")
        return wallet_item.locator("span").nth(1).text_content()

    def get_last_transaction_info(self):
        global_list = self.find_by_testid("global-tx-list")
        wallet_list = self.find_by_testid("wallet-tx-list")

        if global_list.is_visible():
            first_item = global_list.locator(".tx-item").first
        else:
            first_item = wallet_list.locator(".tx-item").first

        expect(first_item).to_be_visible()

        return first_item.text_content()

    def get_last_sent_request_info(self):
        first_item = self.find_by_testid("sent-requests-list").locator(".tx-item").first
        expect(first_item).to_be_visible()
        return first_item.text_content()