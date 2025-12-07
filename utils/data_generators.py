"""
Test data generation utilities.
"""
import random
from typing import Dict
from faker import Faker

from config.constants import (
    MIN_WALLET_BALANCE,
    MAX_WALLET_BALANCE,
    MIN_TRANSFER_AMOUNT,
    MAX_TRANSFER_AMOUNT,
    SUPPORTED_CURRENCIES,
    NEW_WALLET_CURRENCIES,
    TRANSACTION_CATEGORIES,
)

fake = Faker()


def generate_user_data() -> Dict[str, str]:
    """Generate random user registration data."""
    return {
        'username': fake.user_name(),
        'email': fake.email(),
        'full_name': fake.name(),
        'password': fake.password()
    }


def generate_wallet_balance() -> float:
    """Generate a random wallet balance within test range."""
    return round(random.uniform(MIN_WALLET_BALANCE, MAX_WALLET_BALANCE), 2)


def generate_transfer_amount() -> float:
    """Generate a random transfer amount within test range."""
    return round(random.uniform(MIN_TRANSFER_AMOUNT, MAX_TRANSFER_AMOUNT), 2)


def generate_currency() -> str:
    """Generate a random supported currency."""
    return random.choice(SUPPORTED_CURRENCIES)


def generate_new_wallet_currency() -> str:
    """Generate a random new wallet currency."""
    return random.choice(NEW_WALLET_CURRENCIES)


def generate_transaction_category() -> str:
    """Generate a random transaction category."""
    return random.choice(TRANSACTION_CATEGORIES)


def generate_currency_data() -> Dict[str, str]:
    """Generate currency data with name and symbol."""
    currency = generate_currency()
    symbols = {'EUR': '€', 'USD': '$'}
    return {'name': currency, 'symbol': symbols.get(currency, currency)}


def generate_amount(min_amount: float = MIN_TRANSFER_AMOUNT, max_amount: float = MAX_TRANSFER_AMOUNT) -> float:
    """Generate a random amount within specified range."""
    return round(random.uniform(min_amount, max_amount), 2)

