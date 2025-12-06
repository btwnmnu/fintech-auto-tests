from services.base_api import BaseClient


class TransactionClient(BaseClient):

    def get_history(self, token, currency=None, category=None):
        headers = {"Authorization": f"Bearer {token}"}
        params = {}
        if currency: params["currency"] = currency
        if category: params["category"] = category

        return self.get("/transactions", headers=headers, params=params)

    def refund(self, token, tx_id):
        headers = {"Authorization": f"Bearer {token}"}
        return self.post(f"/transactions/refund/{tx_id}", headers=headers)

    def send_money(self, token, receiver_username, amount, currency, category="Transfer"):
        headers = {"Authorization": f"Bearer {token}"}
        payload = {
            "receiver_username": receiver_username,
            "amount": amount,
            "currency": currency,
            "category": category
        }
        return self.post("/transactions/send", headers=headers, json=payload)