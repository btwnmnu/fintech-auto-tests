import random

import pytest
from faker import Faker
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.transfer_page import TransferPage
from services.wallet_api import WalletClient

fake = Faker()

wallet_balance = round(random.uniform(1000, 10000), 2)
amount = round(random.uniform(100, 1000), 2)
currency_data = random.choice([{'name': 'EUR', 'symbol': '€'}, {'name': 'USD', 'symbol': '$'}])

class TestTransfersUI:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.login_page = LoginPage(page)
        self.dashboard_page = DashboardPage(page)
        self.transfer_page = TransferPage(page)

        self.api_wallet = WalletClient()

    @pytest.fixture()
    def reg_sender_and_receiver(self, auth_client, wallet_client):
        sender_info = {
            "username": fake.user_name(),
            "password": fake.password(),
            "full_name": fake.name()
        }
        auth_client.register(sender_info["username"], sender_info["password"], full_name=sender_info["full_name"])
        sender_info['access_token'] = auth_client.login(sender_info["username"], sender_info["password"]).json()["access_token"]
        wallet_client.deposit(sender_info['access_token'], currency_data['name'], wallet_balance)

        receiver_info = {
            "username": fake.user_name(),
            "password": fake.password(),
            "full_name": fake.name()
        }
        auth_client.register(receiver_info["username"], receiver_info["password"], full_name=receiver_info["full_name"])
        receiver_info['access_token'] = auth_client.login(receiver_info["username"], receiver_info["password"]).json()["access_token"]

        return {"receiver_info": receiver_info, "sender_info": sender_info}

    def test_send_money(self, reg_sender_and_receiver):
        sender_info = reg_sender_and_receiver['sender_info']
        receiver_info = reg_sender_and_receiver['receiver_info']

        self.login_page.open()
        self.login_page.login(sender_info['username'], sender_info['password'])
        self.dashboard_page.wait_for_load()

        self.dashboard_page.find_by_testid(f"sidebar-item-{currency_data['name']}").click()

        self.transfer_page.open_send_modal()
        self.transfer_page.send_money(receiver_info['username'], str(amount))
        assert "Sent!" in self.transfer_page.get_success_toast()