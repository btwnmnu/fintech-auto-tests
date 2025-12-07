"""
Validation utilities for test data and responses.
"""
from typing import Dict, Any, Optional


def validate_user_response(data: Dict[str, Any], expected_username: str, expected_email: str, 
                          expected_full_name: str) -> bool:
    """
    Validate user registration/login response structure.
    
    Args:
        data: Response JSON data
        expected_username: Expected username
        expected_email: Expected email
        expected_full_name: Expected full name
        
    Returns:
        True if validation passes
    """
    assert data.get("username") == expected_username, f"Username mismatch: {data.get('username')} != {expected_username}"
    assert data.get("email") == expected_email, f"Email mismatch: {data.get('email')} != {expected_email}"
    assert data.get("full_name") == expected_full_name, f"Full name mismatch: {data.get('full_name')} != {expected_full_name}"
    return True


def validate_wallet_structure(wallet: Dict[str, Any], currency: Optional[str] = None, 
                              balance: Optional[float] = None) -> bool:
    """
    Validate wallet structure in response.
    
    Args:
        wallet: Wallet dictionary
        currency: Expected currency (optional)
        balance: Expected balance (optional)
        
    Returns:
        True if validation passes
    """
    assert "currency" in wallet, "Wallet missing 'currency' field"
    assert "balance" in wallet, "Wallet missing 'balance' field"
    
    if currency:
        assert wallet["currency"] == currency, f"Currency mismatch: {wallet['currency']} != {currency}"
    if balance is not None:
        assert wallet["balance"] == balance, f"Balance mismatch: {wallet['balance']} != {balance}"
    
    return True


def validate_transaction_structure(transaction: Dict[str, Any], expected_type: Optional[str] = None,
                                   expected_currency: Optional[str] = None,
                                   expected_amount: Optional[float] = None) -> bool:
    """
    Validate transaction structure in response.
    
    Args:
        transaction: Transaction dictionary
        expected_type: Expected transaction type (optional)
        expected_currency: Expected currency (optional)
        expected_amount: Expected amount (optional)
        
    Returns:
        True if validation passes
    """
    required_fields = ["type", "currency", "amount"]
    for field in required_fields:
        assert field in transaction, f"Transaction missing '{field}' field"
    
    if expected_type:
        assert transaction["type"] == expected_type, f"Type mismatch: {transaction['type']} != {expected_type}"
    if expected_currency:
        assert transaction["currency"] == expected_currency, f"Currency mismatch: {transaction['currency']} != {expected_currency}"
    if expected_amount is not None:
        assert transaction["amount"] == expected_amount, f"Amount mismatch: {transaction['amount']} != {expected_amount}"
    
    return True


def validate_response_status(response, expected_status: int) -> bool:
    """
    Validate HTTP response status code.
    
    Args:
        response: Response object
        expected_status: Expected status code
        
    Returns:
        True if validation passes
    """
    assert response.status_code == expected_status, \
        f"Status code mismatch: {response.status_code} != {expected_status}"
    return True

