import pytest
from config.constants import DEFAULT_WALLET_BALANCE
from utils.data_generators import generate_transfer_amount


@pytest.mark.api
@pytest.mark.regression
@pytest.mark.slow
class TestCurrencyExchange:

    def test_currency_exchange(self, reg_new_user, wallet_client, auth_client, transaction_client):
        access_token = reg_new_user['access_token']
        amount = generate_transfer_amount()
        wallet_client.deposit(access_token, "USD", amount)

        response = wallet_client.swap(
            token=access_token,
            from_currency="USD",
            to_currency="EUR",
            amount=amount,
        )
        assert response.status_code == 200

        data = response.json()
        converted_amount = data["converted_amount"]
        assert data['status'] == 'ok'

        profile_response = auth_client.get_me(access_token)
        all_wallets = profile_response.json()["wallets"]
        usd_wallet = next(w for w in all_wallets if w["currency"] == "USD")
        eur_wallet = next(w for w in all_wallets if w["currency"] == "EUR")
        assert usd_wallet["balance"] == DEFAULT_WALLET_BALANCE
        assert eur_wallet["balance"] == converted_amount

        history_response_data = transaction_client.get_history(access_token).json()
        assert len(history_response_data) == 3

        incoming_transaction_data = next(t for t in history_response_data if t['counterparty'] == 'swap_from_USD')
        assert incoming_transaction_data['type'] == 'swap'
        assert incoming_transaction_data['currency'] == 'EUR'
        assert incoming_transaction_data['amount'] == converted_amount
        assert incoming_transaction_data['category'] == 'Exchange'

        outgoing_transaction_data = next(t for t in history_response_data if t['counterparty'] == 'swap_to_EUR')
        assert outgoing_transaction_data['type'] == 'swap'
        assert outgoing_transaction_data['currency'] == 'USD'
        assert outgoing_transaction_data['amount'] == amount
        assert outgoing_transaction_data['category'] == 'Exchange'



