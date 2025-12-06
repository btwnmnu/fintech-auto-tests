from services.base_api import BaseClient


class RequestClient(BaseClient):

    def create_request(self, token, payer_username, amount, currency):
        headers = {"Authorization": f"Bearer {token}"}
        payload = {
            "payer_username": payer_username,
            "amount": amount,
            "currency": currency
        }
        return self.post("/requests/create", headers=headers, json=payload)

    def get_pending_requests(self, token):
        headers = {"Authorization": f"Bearer {token}"}
        return self.get("/requests/pending", headers=headers)

    def get_sent_requests(self, token):
        headers = {"Authorization": f"Bearer {token}"}
        return self.get("/requests/sent", headers=headers)

    def pay_request(self, token, request_id):
        headers = {"Authorization": f"Bearer {token}"}
        return self.post(f"/requests/{request_id}/pay", headers=headers)

    def decline_request(self, token, request_id):
        headers = {"Authorization": f"Bearer {token}"}
        return self.post(f"/requests/{request_id}/decline", headers=headers)