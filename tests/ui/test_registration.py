import pytest
from faker import Faker
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from pages.dashboard_page import DashboardPage

fake = Faker()

class TestRegistrationUI:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.login_page = LoginPage(page)
        self.reg_page = RegistrationPage(page)
        self.dashboard_page = DashboardPage(page)

    def test_register_new_user_successfully(self):
        username = fake.user_name()
        email = fake.email()
        full_name = fake.name()
        password = fake.password()

        self.login_page.open()
        self.reg_page.open_registration_modal()
        self.reg_page.register(username, email, full_name, password)
        self.dashboard_page.wait_for_load()
        assert self.dashboard_page.get_user_name() == full_name

    def test_cannot_register_existing_user(self, reg_new_user):
        self.login_page.open()
        self.reg_page.open_registration_modal()
        self.reg_page.register(reg_new_user['username'], fake.email(), fake.name(), reg_new_user['password'])

        error_text = self.reg_page.get_error_message()
        assert "User already exists" in error_text