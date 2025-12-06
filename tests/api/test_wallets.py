import random

new_wallet_currency = random.choice(['BTC', 'GBP', 'RUB'])
existed_wallet_currency = random.choice(['EUR', 'USD'])
amount = round(random.uniform(100, 1000), 2)

class TestWallets:

    def test_open_new_wallet(self, reg_new_user, wallet_client, auth_client):
        access_token = reg_new_user['access_token']

        response = wallet_client.open_wallet(access_token, new_wallet_currency)
        assert response.status_code == 200

        response = auth_client.get_me(access_token)
        wallets = response.json()["wallets"]

        new_wallet = next((w for w in wallets if w["currency"] == new_wallet_currency), None)
        assert new_wallet is not None
        assert new_wallet["balance"] == 0.0

    def test_close_wallet(self, reg_new_user, wallet_client, auth_client):
        access_token = reg_new_user['access_token']

        response = wallet_client.close_wallet(access_token, existed_wallet_currency)
        assert response.status_code == 200

        response = auth_client.get_me(access_token)
        all_wallets = response.json()["wallets"]

        closed_wallet = next((w for w in all_wallets if w["currency"] == existed_wallet_currency), None)
        assert closed_wallet is None

    def test_deposit_money(self, reg_new_user, wallet_client, auth_client):
        access_token = reg_new_user['access_token']

        response = wallet_client.deposit(access_token, existed_wallet_currency, amount)
        assert response.status_code == 200

        all_wallets = auth_client.get_me(access_token).json()["wallets"]
        wallet = next(w for w in all_wallets if w["currency"] == existed_wallet_currency)
        assert wallet["balance"] == amount

    def test_cannot_close_wallet_with_balance(self, reg_new_user, wallet_client):
        access_token = reg_new_user['access_token']
        wallet_client.deposit(access_token, existed_wallet_currency, 10.0)

        response = wallet_client.close_wallet(access_token, existed_wallet_currency)
        assert response.status_code == 400
        assert response.json()["detail"] == "Cannot close wallet with remaining balance"