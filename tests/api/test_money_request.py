import pytest

from utils.data_generators import (
    generate_user_data,
    generate_wallet_balance,
    generate_transfer_amount,
    generate_currency
)


@pytest.mark.api
@pytest.mark.regression
class TestMoneyRequest:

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

        receiver_data = generate_user_data()
        receiver_info = {
            "username": receiver_data['username'],
            "password": receiver_data['password'],
            "full_name": receiver_data['full_name']
        }
        auth_client.register(receiver_info["username"], receiver_info["password"], full_name=receiver_info["full_name"])
        receiver_info['access_token'] = auth_client.login(receiver_info["username"], receiver_info["password"]).json()["access_token"]
        wallet_client.deposit(receiver_info['access_token'], currency, wallet_balance)

        return {
            "receiver_info": receiver_info,
            "sender_info": sender_info,
            "wallet_balance": wallet_balance,
            "currency": currency
        }

    def test_request_money(self, reg_sender_and_receiver, money_request_client, auth_client):
        request_sender_info = reg_sender_and_receiver['sender_info']
        request_receiver_info = reg_sender_and_receiver['receiver_info']
        wallet_balance = reg_sender_and_receiver['wallet_balance']
        currency = reg_sender_and_receiver['currency']
        amount = generate_transfer_amount()

        response = money_request_client.create_request(
            token=request_sender_info["access_token"],
            payer_username=request_receiver_info["username"],
            amount=amount,
            currency=currency
        )
        assert response.status_code == 200

        response = money_request_client.get_pending_requests(request_receiver_info["access_token"]).json()
        request_id = response[0]["id"]
        assert len(response) == 1
        assert response[0]["requester"] == request_sender_info["username"]
        assert response[0]["payer"] == request_receiver_info["username"]
        assert response[0]["amount"] == amount
        assert response[0]["currency"] == currency
        assert response[0]["status"] == 'pending'

        response = money_request_client.pay_request(request_receiver_info["access_token"], request_id)
        assert response.status_code == 200

        data = response.json()
        assert data['status'] == 'ok'
        assert data['message'] == 'Request paid'

        request_receiver_profile = auth_client.get_me(request_receiver_info["access_token"]).json()
        request_receiver_wallet = next(w for w in request_receiver_profile["wallets"] if w["currency"] == currency)
        assert request_receiver_wallet["balance"] == wallet_balance - amount

        request_sender_profile = auth_client.get_me(request_sender_info["access_token"]).json()
        request_sender_wallet = next(w for w in request_sender_profile["wallets"] if w["currency"] == currency)
        assert request_sender_wallet["balance"] == amount