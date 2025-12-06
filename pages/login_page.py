from pages.base_page import BasePage


class LoginPage(BasePage):
    def login(self, username, password):
        self.find_by_testid("login-input-username").wait_for(state="visible")

        self.find_by_testid("login-input-username").fill(username)
        self.find_by_testid("login-input-password").fill(password)
        self.find_by_testid("login-btn-submit").click()

    def get_error_message(self):
        return self.page.locator(".toast.error").text_content()