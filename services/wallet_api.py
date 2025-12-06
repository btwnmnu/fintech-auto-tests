from services.base_api import BaseClient

class WalletClient(BaseClient):
    def get_available_currencies(self, token):
        headers = {"Authorization": f"Bearer {token}"}
        return self.get("/wallets/available", headers=headers)

    def open_wallet(self, token, currency):
        headers = {"Authorization": f"Bearer {token}"}
        payload = {"currency": currency}
        return self.post("/wallets/open", headers=headers, json=payload)

    def close_wallet(self, token, currency):
        headers = {"Authorization": f"Bearer {token}"}
        payload = {"currency": currency}
        return self.post("/wallets/close", headers=headers, json=payload)

    def deposit(self, token, currency, amount):
        headers = {"Authorization": f"Bearer {token}"}
        payload = {"currency": currency, "amount": amount}
        return self.post("/wallets/deposit", headers=headers, json=payload)

    def swap(self, token, from_currency, to_currency, amount):
        headers = {"Authorization": f"Bearer {token}"}
        payload = {
            "from_currency": from_currency,
            "to_currency": to_currency,
            "amount": amount
        }
        return self.post("/wallets/swap", headers=headers, json=payload)