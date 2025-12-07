import pytest

from config.constants import DEFAULT_TRANSACTION_CATEGORY
from utils.data_generators import (
    generate_user_data,
    generate_wallet_balance,
    generate_transfer_amount,
    generate_currency,
    generate_transaction_category
)


@pytest.mark.api
@pytest.mark.regression
class TestTransfers:

    @pytest.fixture()
    def reg_sender_and_receiver(self, auth_client, wallet_client):
        wallet_balance = generate_wallet_balance()
        currency = generate_currency()
        
        sender_data = generate_user_data()
        sender_info = {
            "username": sender_data['username'],
            "password": sender_data['password'],
            "full_name": sender_data['full_name']
        }
        auth_client.register(sender_info["username"], sender_info["password"], full_name=sender_info["full_name"])
        sender_info['access_token'] = auth_client.login(sender_info["username"], sender_info["password"]).json()["access_token"]
        wallet_client.deposit(sender_info['access_token'], currency, wallet_balance)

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
            "wallet_balance": wallet_balance,
            "currency": currency
        }

    def test_send_money(self, reg_sender_and_receiver, auth_client, transaction_client):
        sender_info = reg_sender_and_receiver['sender_info']
        receiver_info = reg_sender_and_receiver['receiver_info']
        wallet_balance = reg_sender_and_receiver['wallet_balance']
        currency = reg_sender_and_receiver['currency']
        amount = generate_transfer_amount()
        category = generate_transaction_category()

        response = transaction_client.send_money(
            token=sender_info["access_token"],
            receiver_username=receiver_info["username"],
            amount=amount,
            currency=currency,
            category=category
        )
        assert response.status_code == 200
        assert response.json()['status'] == 'ok'

        sender_profile = auth_client.get_me(sender_info["access_token"]).json()
        sender_wallet = next(w for w in sender_profile["wallets"] if w["currency"] == currency)
        assert sender_wallet["balance"] == wallet_balance - amount

        receiver_profile = auth_client.get_me(receiver_info["access_token"]).json()
        receiver_wallet = next(w for w in receiver_profile["wallets"] if w["currency"] == currency)
        assert receiver_wallet["balance"] == amount

        sender_transactions = transaction_client.get_history(sender_info["access_token"]).json()
        transfer_out = next(t for t in sender_transactions if t['type'] == 'transfer_out')
        assert transfer_out['currency'] == currency
        assert transfer_out['amount'] == amount
        assert transfer_out['category'] == category
        assert transfer_out['counterparty'] == receiver_info["username"]
        assert transfer_out['counterparty_full_name'] == receiver_info["full_name"]

        receiver_transactions = transaction_client.get_history(receiver_info["access_token"]).json()
        transfer_in = next(t for t in receiver_transactions if t['type'] == 'transfer_in')
        assert transfer_in['currency'] == currency
        assert transfer_in['amount'] == amount
        assert transfer_in['category'] == DEFAULT_TRANSACTION_CATEGORY
        assert transfer_in['counterparty'] == sender_info["username"]
        assert transfer_in['counterparty_full_name'] == sender_info["full_name"]

    def test_insufficient_funds_transfer(self, reg_sender_and_receiver, transaction_client):
        sender_info = reg_sender_and_receiver['sender_info']
        receiver_info = reg_sender_and_receiver['receiver_info']
        wallet_balance = reg_sender_and_receiver['wallet_balance']
        currency = reg_sender_and_receiver['currency']

        response = transaction_client.send_money(
            token=sender_info["access_token"],
            receiver_username=receiver_info["username"],
            amount=wallet_balance * 2,
            currency=currency,
        )
        assert response.status_code == 400
        assert response.json()["detail"] == "Insufficient funds"