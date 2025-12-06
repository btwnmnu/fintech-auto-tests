from playwright.sync_api import expect
from pages.base_page import BasePage


class RegistrationPage(BasePage):

    def open_registration_modal(self):
        self.find_by_testid("link-register").click()
        expect(self.find_by_testid("reg-input-username")).to_be_visible()

    def register(self, username, email, full_name, password):
        self.find_by_testid("reg-input-username").fill(username)
        self.find_by_testid("reg-input-email").fill(email)
        self.find_by_testid("reg-input-fullname").fill(full_name)
        self.find_by_testid("reg-input-password").fill(password)
        self.find_by_testid("reg-btn-submit").click()

    def get_error_message(self):
        error_toast = self.page.locator(".toast.error")
        expect(error_toast).to_be_visible()
        return error_toast.text_content()