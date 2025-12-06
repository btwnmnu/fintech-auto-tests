import requests
import allure
import json
from config import BASE_URL


class BaseClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"

        with allure.step(f"API Request: {method} {endpoint}"):
            headers = dict(self.session.headers)
            if kwargs.get("headers"):
                headers.update(kwargs["headers"])

            request_info = f"URL: {url}\nMethod: {method}\nHeaders: {headers}"

            allure.attach(
                body=request_info,
                name="Request Info",
                attachment_type=allure.attachment_type.TEXT
            )

            if kwargs.get('json'):
                allure.attach(
                    body=json.dumps(kwargs['json'], indent=4, ensure_ascii=False),
                    name="Request Body (JSON)",
                    attachment_type=allure.attachment_type.JSON
                )

            if kwargs.get('params'):
                allure.attach(
                    body=json.dumps(kwargs['params'], indent=4, ensure_ascii=False),
                    name="Request Params",
                    attachment_type=allure.attachment_type.JSON
                )

            response = self.session.request(method, url, **kwargs)

            allure.attach(
                body=str(response.status_code),
                name="Response Status Code",
                attachment_type=allure.attachment_type.TEXT
            )

            try:
                response_json = response.json()
                allure.attach(
                    body=json.dumps(response_json, indent=4, ensure_ascii=False),
                    name="Response Body (JSON)",
                    attachment_type=allure.attachment_type.JSON
                )
            except ValueError:
                if response.text:
                    allure.attach(
                        body=response.text,
                        name="Response Body (Text)",
                        attachment_type=allure.attachment_type.TEXT
                    )

            return response

    def get(self, endpoint, **kwargs):
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self._request("PUT", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self._request("DELETE", endpoint, **kwargs)