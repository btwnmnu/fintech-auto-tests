"""
Application constants and configuration values.
"""

# Default user limits and balances
DEFAULT_MONTHLY_LIMIT = 1000.0
DEFAULT_SAVINGS_BALANCE = 0.0
DEFAULT_WALLET_BALANCE = 0.0

# Test data ranges
MIN_WALLET_BALANCE = 1000.0
MAX_WALLET_BALANCE = 10000.0
MIN_TRANSFER_AMOUNT = 100.0
MAX_TRANSFER_AMOUNT = 1000.0
MIN_DEPOSIT_AMOUNT = 10.0

# Supported currencies
SUPPORTED_CURRENCIES = ['EUR', 'USD']
NEW_WALLET_CURRENCIES = ['BTC', 'GBP', 'RUB']
ALL_CURRENCIES = SUPPORTED_CURRENCIES + NEW_WALLET_CURRENCIES

# Transaction categories
TRANSACTION_CATEGORIES = [
    "Food",
    "Transport",
    "Shopping",
    "Entertainment",
    "Utilities",
    "Health",
    "Transfer",
    "Top Up",
    "Exchange",
    "Salary",
    "General",
    "Refund",
    "Invoice",
]

# Default category
DEFAULT_TRANSACTION_CATEGORY = "Transfer"

# API timeout settings
API_TIMEOUT = 30  # seconds
API_CONNECT_TIMEOUT = 10  # seconds

# Retry settings
MAX_RETRIES = 3
RETRY_DELAY = 1  # seconds

