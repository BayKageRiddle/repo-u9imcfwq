"""Data conversion utilities."""

import json
from typing import Any


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def km_to_miles(km: float) -> float:
    """Convert kilometers to miles."""
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers."""
    return miles / 0.621371


def kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds."""
    return kg * 2.20462


def pounds_to_kg(pounds: float) -> float:
    """Convert pounds to kilograms."""
    return pounds / 2.20462


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert a hex color string to an RGB tuple.

    Raises:
        ValueError: If the hex color string is invalid.
    """
    hex_color = hex_color.lstrip("#")
    if len(hex_color) == 3:
        hex_color = "".join(c * 2 for c in hex_color)
    if len(hex_color) != 6:
        raise ValueError(f"Invalid hex color: #{hex_color}")
    try:
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)
    except ValueError:
        raise ValueError(f"Invalid hex color: #{hex_color}")
    return (r, g, b)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert RGB values to a hex color string.

    Raises:
        ValueError: If any RGB value is out of range [0, 255].
    """
    for val, name in [(r, "r"), (g, "g"), (b, "b")]:
        if not 0 <= val <= 255:
            raise ValueError(f"{name} must be between 0 and 255, got {val}")
    return f"#{r:02x}{g:02x}{b:02x}"


def int_to_roman(num: int) -> str:
    """Convert an integer to a Roman numeral string.

    Raises:
        ValueError: If num is not in range [1, 3999].
    """
    if not 1 <= num <= 3999:
        raise ValueError("Number must be between 1 and 3999")
    val_sym = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]
    result = ""
    for val, sym in val_sym:
        while num >= val:
            result += sym
            num -= val
    return result


def roman_to_int(s: str) -> int:
    """Convert a Roman numeral string to an integer.

    Raises:
        ValueError: If the string is not a valid Roman numeral.
    """
    roman_values = {
        "I": 1, "V": 5, "X": 10, "L": 50,
        "C": 100, "D": 500, "M": 1000,
    }
    s = s.upper()
    for c in s:
        if c not in roman_values:
            raise ValueError(f"Invalid Roman numeral character: {c}")

    total = 0
    prev = 0
    for c in reversed(s):
        curr = roman_values[c]
        if curr < prev:
            total -= curr
        else:
            total += curr
        prev = curr
    return total


def flatten_dict(d: dict, parent_key: str = "", sep: str = ".") -> dict:
    """Flatten a nested dictionary.

    Example:
        {"a": {"b": 1, "c": {"d": 2}}} -> {"a.b": 1, "a.c.d": 2}
    """
    items: list[tuple[str, Any]] = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def unflatten_dict(d: dict, sep: str = ".") -> dict:
    """Unflatten a flattened dictionary.

    Example:
        {"a.b": 1, "a.c.d": 2} -> {"a": {"b": 1, "c": {"d": 2}}}
    """
    result: dict = {}
    for key, value in d.items():
        parts = key.split(sep)
        current = result
        for part in parts[:-1]:
            if part not in current:
                current[part] = {}
            current = current[part]
        current[parts[-1]] = value
    return result
