import pytest
from pages.login_page import LoginPage
from pages.wallet_page import WalletPage
from utils.data_generators import generate_new_wallet_currency


@pytest.mark.ui
@pytest.mark.regression
class TestWalletsUI:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.login_page = LoginPage(page)
        self.wallet_page = WalletPage(page)

    def test_user_can_create_new_wallet(self, reg_new_user):
        new_wallet_currency = generate_new_wallet_currency()
        
        self.login_page.open()
        self.login_page.login(reg_new_user['username'], reg_new_user['password'])
        self.wallet_page.open_create_modal()
        self.wallet_page.select_currency(new_wallet_currency)
        self.wallet_page.submit_creation()
        self.wallet_page.verify_wallet_exists(new_wallet_currency)