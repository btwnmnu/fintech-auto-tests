from playwright.sync_api import expect
from pages.base_page import BasePage


class TransferPage(BasePage):

    def open_send_modal(self):
        self.find_by_testid("btn-send").click()
        expect(self.find_by_testid("send-input-receiver")).to_be_visible()

    def send_money(self, receiver: str, amount: str):
        self.find_by_testid("send-input-receiver").fill(receiver)
        self.find_by_testid("send-input-amount").fill(str(amount))
        self.find_by_testid("send-btn-submit").click()

    def navigate_to_requests(self):
        self.find_by_testid("nav-requests").click()
        expect(self.find_by_testid("btn-new-request")).to_be_visible()

    def open_request_modal(self):
        self.find_by_testid("btn-new-request").click()
        expect(self.find_by_testid("req-input-payer")).to_be_visible()

    def request_money(self, payer: str, amount: str):
        self.find_by_testid("req-input-payer").fill(payer)
        self.find_by_testid("req-input-amount").fill(str(amount))
        self.find_by_testid("req-btn-submit").click()

    def get_success_toast(self):
        toast = self.page.locator(".toast.success")
        expect(toast).to_be_visible()
        return toast.text_content()