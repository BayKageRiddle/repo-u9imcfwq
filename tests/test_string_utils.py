"""Tests for string_utils module."""

import pytest

from src.string_utils import (
    reverse,
    is_palindrome,
    capitalize_words,
    count_vowels,
    count_consonants,
    truncate,
    slugify,
    extract_emails,
    wrap_text,
    caesar_cipher,
)


class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("bcdfg") == 0

    def test_mixed_case(self):
        assert count_vowels("HELLO") == 2

    def test_empty(self):
        assert count_vowels("") == 0


class TestCountConsonants:
    def test_basic(self):
        assert count_consonants("hello") == 3

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_with_numbers(self):
        assert count_consonants("h3llo") == 3

    def test_empty(self):
        assert count_consonants("") == 0


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hello", 10) == "hello"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="~") == "hello w~"

    def test_max_length_less_than_suffix_raises(self):
        with pytest.raises(ValueError):
            truncate("hello", 2, suffix="...")


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_characters(self):
        assert slugify("Hello, World! How are you?") == "hello-world-how-are-you"

    def test_multiple_spaces(self):
        assert slugify("hello   world") == "hello-world"

    def test_leading_trailing(self):
        assert slugify("  hello  ") == "hello"


class TestExtractEmails:
    def test_single_email(self):
        assert extract_emails("Contact me at user@example.com") == ["user@example.com"]

    def test_multiple_emails(self):
        text = "Send to a@b.com and c@d.org"
        assert extract_emails(text) == ["a@b.com", "c@d.org"]

    def test_no_emails(self):
        assert extract_emails("no emails here") == []


class TestWrapText:
    def test_basic_wrapping(self):
        text = "hello world foo bar"
        result = wrap_text(text, width=11)
        assert result == "hello world\nfoo bar"

    def test_no_wrapping_needed(self):
        assert wrap_text("short", width=80) == "short"

    def test_zero_width_raises(self):
        with pytest.raises(ValueError):
            wrap_text("hello", width=0)

    def test_long_word(self):
        result = wrap_text("superlongword next", width=5)
        assert "superlongword" in result

    def test_empty_string(self):
        assert wrap_text("", width=10) == ""


class TestCaesarCipher:
    def test_basic_shift(self):
        assert caesar_cipher("abc", 1) == "bcd"

    def test_wrap_around(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_uppercase(self):
        assert caesar_cipher("ABC", 1) == "BCD"

    def test_mixed_case(self):
        assert caesar_cipher("Hello", 1) == "Ifmmp"

    def test_non_alpha_unchanged(self):
        assert caesar_cipher("Hello, World!", 1) == "Ifmmp, Xpsme!"

    def test_negative_shift(self):
        assert caesar_cipher("bcd", -1) == "abc"

    def test_full_rotation(self):
        assert caesar_cipher("hello", 26) == "hello"
