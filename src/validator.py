"""Input validation utilities."""

import re
from typing import Any


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))


def is_valid_phone(phone: str) -> bool:
    """Validate a phone number (US format).

    Accepts formats: (123) 456-7890, 123-456-7890, 1234567890, +1-123-456-7890
    """
    pattern = r"^(\+1[-.]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}$"
    return bool(re.match(pattern, phone))


def is_valid_ipv4(ip: str) -> bool:
    """Validate an IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == "0":
            return False
    return True


def is_strong_password(password: str) -> bool:
    """Check if a password meets strength requirements.

    Requirements:
        - At least 8 characters long
        - Contains at least one uppercase letter
        - Contains at least one lowercase letter
        - Contains at least one digit
        - Contains at least one special character
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_credit_card(number: str) -> bool:
    """Validate a credit card number using the Luhn algorithm."""
    digits = number.replace(" ", "").replace("-", "")
    if not digits.isdigit() or len(digits) < 13 or len(digits) > 19:
        return False

    total = 0
    reverse_digits = digits[::-1]
    for i, digit in enumerate(reverse_digits):
        n = int(digit)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def validate_range(
    value: float,
    min_val: float | None = None,
    max_val: float | None = None,
) -> bool:
    """Validate that a value is within the specified range."""
    if min_val is not None and value < min_val:
        return False
    if max_val is not None and value > max_val:
        return False
    return True


def is_valid_date(date_str: str, fmt: str = "YYYY-MM-DD") -> bool:
    """Validate a date string against a format.

    Supports: YYYY-MM-DD, MM/DD/YYYY, DD-MM-YYYY
    """
    patterns = {
        "YYYY-MM-DD": r"^\d{4}-(\d{2})-(\d{2})$",
        "MM/DD/YYYY": r"^(\d{2})/(\d{2})/\d{4}$",
        "DD-MM-YYYY": r"^(\d{2})-(\d{2})-\d{4}$",
    }
    pattern = patterns.get(fmt)
    if not pattern:
        return False
    match = re.match(pattern, date_str)
    if not match:
        return False

    if fmt == "YYYY-MM-DD":
        month, day = int(match.group(1)), int(match.group(2))
    elif fmt == "MM/DD/YYYY":
        month, day = int(match.group(1)), int(match.group(2))
    else:
        day, month = int(match.group(1)), int(match.group(2))

    return 1 <= month <= 12 and 1 <= day <= 31
