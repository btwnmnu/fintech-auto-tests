import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


@pytest.mark.ui
@pytest.mark.regression
class TestLoginUI:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.login_page = LoginPage(page)
        self.dashboard_page = DashboardPage(page)

    @pytest.mark.smoke
    def test_user_can_login_via_ui(self, reg_new_user):
        self.login_page.open()
        self.login_page.login(reg_new_user['username'], reg_new_user['password'])
        self.dashboard_page.wait_for_load()
        assert self.dashboard_page.get_user_name() == reg_new_user['full_name']

    def test_login_with_wrong_password(self, reg_new_user):
        self.login_page.open()
        self.login_page.login(reg_new_user['username'], "wrong_password")
        assert "Invalid credentials" in self.login_page.get_error_message()