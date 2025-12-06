import requests
from config import BASE_URL


class BaseClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, **kwargs)

        print(f"\n➡️ {method} {url}")
        if kwargs.get('json'):
            print(f"   Payload: {kwargs['json']}")
        print(f"⬅️ Status: {response.status_code}")

        return response

    def get(self, endpoint, **kwargs):
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self._request("POST", endpoint, **kwargs)