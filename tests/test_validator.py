"""Tests for validator module."""

import pytest

from src.validator import (
    is_valid_email,
    is_valid_url,
    is_valid_phone,
    is_valid_ipv4,
    is_strong_password,
    is_valid_credit_card,
    validate_range,
    is_valid_date,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("user.name@example.com") is True
        assert is_valid_email("user+tag@example.co.uk") is True

    def test_invalid_emails(self):
        assert is_valid_email("") is False
        assert is_valid_email("user") is False
        assert is_valid_email("user@") is False
        assert is_valid_email("@example.com") is False
        assert is_valid_email("user@.com") is False


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("http://example.com") is True
        assert is_valid_url("https://example.com") is True
        assert is_valid_url("https://example.com/path?q=1") is True

    def test_invalid_urls(self):
        assert is_valid_url("") is False
        assert is_valid_url("example.com") is False
        assert is_valid_url("ftp://example.com") is False


class TestIsValidPhone:
    def test_valid_phones(self):
        assert is_valid_phone("1234567890") is True
        assert is_valid_phone("123-456-7890") is True
        assert is_valid_phone("(123) 456-7890") is True
        assert is_valid_phone("+1-123-456-7890") is True

    def test_invalid_phones(self):
        assert is_valid_phone("") is False
        assert is_valid_phone("12345") is False
        assert is_valid_phone("abc-def-ghij") is False


class TestIsValidIpv4:
    def test_valid_ips(self):
        assert is_valid_ipv4("192.168.1.1") is True
        assert is_valid_ipv4("0.0.0.0") is True
        assert is_valid_ipv4("255.255.255.255") is True

    def test_invalid_ips(self):
        assert is_valid_ipv4("") is False
        assert is_valid_ipv4("256.1.1.1") is False
        assert is_valid_ipv4("1.2.3") is False
        assert is_valid_ipv4("1.2.3.4.5") is False
        assert is_valid_ipv4("01.02.03.04") is False
        assert is_valid_ipv4("a.b.c.d") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Abc12345!") is True
        assert is_strong_password("P@ssw0rd!") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("abcdef1!") is False

    def test_no_lowercase(self):
        assert is_strong_password("ABCDEF1!") is False

    def test_no_digit(self):
        assert is_strong_password("Abcdefg!") is False

    def test_no_special(self):
        assert is_strong_password("Abcdef12") is False


class TestIsValidCreditCard:
    def test_valid_card_numbers(self):
        # Standard Luhn-valid test numbers
        assert is_valid_credit_card("4111111111111111") is True  # Visa test
        assert is_valid_credit_card("5500000000000004") is True  # MC test

    def test_card_with_spaces(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_card_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111") is True

    def test_invalid_card(self):
        assert is_valid_credit_card("1234567890123456") is False

    def test_too_short(self):
        assert is_valid_credit_card("123") is False

    def test_non_digits(self):
        assert is_valid_credit_card("abcdefghijklmnop") is False


class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, min_val=0, max_val=10) is True

    def test_at_boundaries(self):
        assert validate_range(0, min_val=0, max_val=10) is True
        assert validate_range(10, min_val=0, max_val=10) is True

    def test_below_min(self):
        assert validate_range(-1, min_val=0) is False

    def test_above_max(self):
        assert validate_range(11, max_val=10) is False

    def test_no_bounds(self):
        assert validate_range(999999) is True

    def test_only_min(self):
        assert validate_range(5, min_val=0) is True
        assert validate_range(-1, min_val=0) is False

    def test_only_max(self):
        assert validate_range(5, max_val=10) is True
        assert validate_range(11, max_val=10) is False


class TestIsValidDate:
    def test_valid_yyyy_mm_dd(self):
        assert is_valid_date("2024-01-15") is True
        assert is_valid_date("2024-12-31") is True

    def test_invalid_yyyy_mm_dd(self):
        assert is_valid_date("2024-13-01") is False
        assert is_valid_date("2024-00-01") is False
        assert is_valid_date("2024-01-32") is False
        assert is_valid_date("not-a-date") is False

    def test_valid_mm_dd_yyyy(self):
        assert is_valid_date("01/15/2024", fmt="MM/DD/YYYY") is True

    def test_invalid_mm_dd_yyyy(self):
        assert is_valid_date("13/01/2024", fmt="MM/DD/YYYY") is False

    def test_valid_dd_mm_yyyy(self):
        assert is_valid_date("15-01-2024", fmt="DD-MM-YYYY") is True

    def test_invalid_dd_mm_yyyy(self):
        assert is_valid_date("01-13-2024", fmt="DD-MM-YYYY") is False

    def test_unsupported_format(self):
        assert is_valid_date("2024/01/15", fmt="YYYY/MM/DD") is False
