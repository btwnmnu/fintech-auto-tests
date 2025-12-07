import requests
import allure
import json
import time
from typing import Optional
from requests.exceptions import (
    RequestException,
    Timeout,
    ConnectionError,
    HTTPError
)

from config import BASE_URL
from config.constants import API_TIMEOUT, API_CONNECT_TIMEOUT, MAX_RETRIES, RETRY_DELAY


class APIError(Exception):
    """Custom exception for API errors."""
    pass


class BaseClient:
    def __init__(self, timeout: Optional[int] = None, connect_timeout: Optional[int] = None):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.timeout = timeout or API_TIMEOUT
        self.connect_timeout = connect_timeout or API_CONNECT_TIMEOUT

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        
        # Set default timeout if not provided
        if 'timeout' not in kwargs:
            kwargs['timeout'] = (self.connect_timeout, self.timeout)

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

            # Retry logic for transient errors
            last_exception = None
            for attempt in range(MAX_RETRIES):
                try:
                    response = self.session.request(method, url, **kwargs)
                    break
                except (ConnectionError, Timeout) as e:
                    last_exception = e
                    if attempt < MAX_RETRIES - 1:
                        time.sleep(RETRY_DELAY * (attempt + 1))  # Exponential backoff
                        continue
                    else:
                        error_msg = f"Request failed after {MAX_RETRIES} attempts: {str(e)}"
                        allure.attach(
                            body=error_msg,
                            name="Request Error",
                            attachment_type=allure.attachment_type.TEXT
                        )
                        raise APIError(error_msg) from e
                except RequestException as e:
                    error_msg = f"Request exception: {str(e)}"
                    allure.attach(
                        body=error_msg,
                        name="Request Error",
                        attachment_type=allure.attachment_type.TEXT
                    )
                    raise APIError(error_msg) from e
            else:
                if last_exception:
                    raise APIError(f"Request failed after {MAX_RETRIES} attempts") from last_exception

            # Check for HTTP errors
            try:
                response.raise_for_status()
            except HTTPError as e:
                error_msg = f"HTTP error {response.status_code}: {response.text}"
                allure.attach(
                    body=error_msg,
                    name="HTTP Error",
                    attachment_type=allure.attachment_type.TEXT
                )
                # Don't raise here - let tests decide how to handle HTTP errors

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