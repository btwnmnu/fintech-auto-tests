import pytest
from faker import Faker

from services.auth_api import AuthClient
from services.wallet_api import WalletClient
from services.money_request_api import RequestClient
from services.transaction_api import TransactionClient

fake = Faker()


@pytest.fixture()
def auth_client():
    return AuthClient()


@pytest.fixture()
def wallet_client():
    return WalletClient()


@pytest.fixture()
def transaction_client():
    return TransactionClient()


@pytest.fixture()
def money_request_client():
    return RequestClient()


@pytest.fixture()
def reg_new_user(auth_client):
    user_info = {
        'username': fake.user_name(),
        'email': fake.email(),
        'full_name': fake.name(),
        'password': fake.password()
    }
    auth_client.register(
        username=user_info['username'],
        password=user_info['password'],
        email=user_info['email'],
        full_name=user_info['full_name']
    )
    user_info['access_token'] = auth_client.login(user_info['username'], user_info['password']).json()["access_token"]
    return user_info
