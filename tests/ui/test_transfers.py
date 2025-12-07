import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.transfer_page import TransferPage
from services.wallet_api import WalletClient
from utils.data_generators import (
    generate_user_data,
    generate_wallet_balance,
    generate_transfer_amount,
    generate_currency_data
)


@pytest.mark.ui
@pytest.mark.regression
class TestTransfersUI:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.login_page = LoginPage(page)
        self.dashboard_page = DashboardPage(page)
        self.transfer_page = TransferPage(page)

        self.api_wallet = WalletClient()

    @pytest.fixture()
    def reg_sender_and_receiver(self, auth_client, wallet_client):
        wallet_balance = generate_wallet_balance()
        currency_data = generate_currency_data()
        
        sender_data = generate_user_data()
        sender_info = {
            "username": sender_data['username'],
            "password": sender_data['password'],
            "full_name": sender_data['full_name']
        }
        auth_client.register(sender_info["username"], sender_info["password"], full_name=sender_info["full_name"])
        sender_info['access_token'] = auth_client.login(sender_info["username"], sender_info["password"]).json()["access_token"]
        wallet_client.deposit(sender_info['access_token'], currency_data['name'], wallet_balance)

        receiver_data = generate_user_data()
        receiver_info = {
            "username": receiver_data['username'],
            "password": receiver_data['password'],
            "full_name": receiver_data['full_name']
        }
        auth_client.register(receiver_info["username"], receiver_info["password"], full_name=receiver_info["full_name"])
        receiver_info['access_token'] = auth_client.login(receiver_info["username"], receiver_info["password"]).json()["access_token"]

        return {
            "receiver_info": receiver_info,
            "sender_info": sender_info,
            "currency_data": currency_data
        }

    def test_send_money(self, reg_sender_and_receiver):
        sender_info = reg_sender_and_receiver['sender_info']
        receiver_info = reg_sender_and_receiver['receiver_info']
        currency_data = reg_sender_and_receiver['currency_data']
        amount = generate_transfer_amount()

        self.login_page.open()
        self.login_page.login(sender_info['username'], sender_info['password'])
        self.dashboard_page.wait_for_load()

        self.dashboard_page.find_by_testid(f"sidebar-item-{currency_data['name']}").click()

        self.transfer_page.open_send_modal()
        self.transfer_page.send_money(receiver_info['username'], str(amount))
        assert "Sent!" in self.transfer_page.get_success_toast()