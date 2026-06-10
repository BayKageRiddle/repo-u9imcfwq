"""String manipulation utilities."""

import re
from typing import Optional


def reverse(s: str) -> str:
    """Return the reversed string."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring non-alphanumeric)."""
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    return " ".join(word.capitalize() for word in s.split())


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string."""
    return sum(1 for c in s.lower() if c in "aeiou")


def count_consonants(s: str) -> int:
    """Count the number of consonants in a string."""
    return sum(1 for c in s.lower() if c.isalpha() and c not in "aeiou")


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to max_length, adding suffix if truncated.

    Raises:
        ValueError: If max_length is less than the length of the suffix.
    """
    if max_length < len(suffix):
        raise ValueError("max_length must be >= length of suffix")
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def slugify(s: str) -> str:
    """Convert a string to a URL-friendly slug."""
    s = s.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def extract_emails(text: str) -> list[str]:
    """Extract all email addresses from the given text."""
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)


def wrap_text(text: str, width: int = 80) -> str:
    """Wrap text to specified width."""
    if width <= 0:
        raise ValueError("Width must be positive")
    words = text.split()
    lines: list[str] = []
    current_line: list[str] = []
    current_length = 0

    for word in words:
        if current_length + len(word) + (1 if current_line else 0) > width:
            if current_line:
                lines.append(" ".join(current_line))
                current_line = [word]
                current_length = len(word)
            else:
                lines.append(word)
                current_length = 0
        else:
            current_line.append(word)
            current_length += len(word) + (1 if len(current_line) > 1 else 0)

    if current_line:
        lines.append(" ".join(current_line))

    return "\n".join(lines)


def caesar_cipher(text: str, shift: int) -> str:
    """Encrypt text using Caesar cipher with the given shift."""
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)
