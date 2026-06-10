"""Tests for converter module."""

import pytest

from src.converter import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    km_to_miles,
    miles_to_km,
    kg_to_pounds,
    pounds_to_kg,
    hex_to_rgb,
    rgb_to_hex,
    int_to_roman,
    roman_to_int,
    flatten_dict,
    unflatten_dict,
)


class TestTemperature:
    def test_celsius_to_fahrenheit_freezing(self):
        assert celsius_to_fahrenheit(0) == 32

    def test_celsius_to_fahrenheit_boiling(self):
        assert celsius_to_fahrenheit(100) == 212

    def test_celsius_to_fahrenheit_negative(self):
        assert celsius_to_fahrenheit(-40) == -40

    def test_fahrenheit_to_celsius_freezing(self):
        assert fahrenheit_to_celsius(32) == 0

    def test_fahrenheit_to_celsius_boiling(self):
        assert fahrenheit_to_celsius(212) == 100

    def test_fahrenheit_to_celsius_negative(self):
        assert fahrenheit_to_celsius(-40) == -40

    def test_roundtrip(self):
        for c in [-20, 0, 25, 37, 100]:
            assert abs(fahrenheit_to_celsius(celsius_to_fahrenheit(c)) - c) < 1e-9


class TestDistance:
    def test_km_to_miles(self):
        assert abs(km_to_miles(1) - 0.621371) < 1e-6

    def test_km_to_miles_zero(self):
        assert km_to_miles(0) == 0

    def test_miles_to_km(self):
        assert abs(miles_to_km(1) - 1.60934) < 1e-3

    def test_miles_to_km_zero(self):
        assert miles_to_km(0) == 0

    def test_roundtrip(self):
        assert abs(miles_to_km(km_to_miles(10)) - 10) < 1e-6


class TestWeight:
    def test_kg_to_pounds(self):
        assert abs(kg_to_pounds(1) - 2.20462) < 1e-5

    def test_kg_to_pounds_zero(self):
        assert kg_to_pounds(0) == 0

    def test_pounds_to_kg(self):
        assert abs(pounds_to_kg(1) - 0.453592) < 1e-3

    def test_pounds_to_kg_zero(self):
        assert pounds_to_kg(0) == 0

    def test_roundtrip(self):
        assert abs(pounds_to_kg(kg_to_pounds(50)) - 50) < 1e-6


class TestHexRgb:
    def test_hex_to_rgb_black(self):
        assert hex_to_rgb("#000000") == (0, 0, 0)

    def test_hex_to_rgb_white(self):
        assert hex_to_rgb("#ffffff") == (255, 255, 255)

    def test_hex_to_rgb_red(self):
        assert hex_to_rgb("#ff0000") == (255, 0, 0)

    def test_hex_to_rgb_no_hash(self):
        assert hex_to_rgb("00ff00") == (0, 255, 0)

    def test_hex_to_rgb_shorthand(self):
        assert hex_to_rgb("#fff") == (255, 255, 255)

    def test_hex_to_rgb_invalid_length(self):
        with pytest.raises(ValueError):
            hex_to_rgb("#12345")

    def test_hex_to_rgb_invalid_chars(self):
        with pytest.raises(ValueError):
            hex_to_rgb("#gggggg")

    def test_rgb_to_hex_black(self):
        assert rgb_to_hex(0, 0, 0) == "#000000"

    def test_rgb_to_hex_white(self):
        assert rgb_to_hex(255, 255, 255) == "#ffffff"

    def test_rgb_to_hex_red(self):
        assert rgb_to_hex(255, 0, 0) == "#ff0000"

    def test_rgb_to_hex_out_of_range(self):
        with pytest.raises(ValueError):
            rgb_to_hex(256, 0, 0)

    def test_rgb_to_hex_negative(self):
        with pytest.raises(ValueError):
            rgb_to_hex(-1, 0, 0)

    def test_roundtrip(self):
        r, g, b = 100, 150, 200
        assert hex_to_rgb(rgb_to_hex(r, g, b)) == (r, g, b)


class TestRomanNumerals:
    def test_int_to_roman_basic(self):
        assert int_to_roman(1) == "I"
        assert int_to_roman(4) == "IV"
        assert int_to_roman(9) == "IX"
        assert int_to_roman(14) == "XIV"
        assert int_to_roman(40) == "XL"
        assert int_to_roman(90) == "XC"
        assert int_to_roman(400) == "CD"
        assert int_to_roman(900) == "CM"

    def test_int_to_roman_large(self):
        assert int_to_roman(3999) == "MMMCMXCIX"
        assert int_to_roman(1994) == "MCMXCIV"

    def test_int_to_roman_out_of_range(self):
        with pytest.raises(ValueError):
            int_to_roman(0)
        with pytest.raises(ValueError):
            int_to_roman(4000)

    def test_roman_to_int_basic(self):
        assert roman_to_int("I") == 1
        assert roman_to_int("IV") == 4
        assert roman_to_int("IX") == 9
        assert roman_to_int("XL") == 40
        assert roman_to_int("XC") == 90
        assert roman_to_int("CD") == 400
        assert roman_to_int("CM") == 900

    def test_roman_to_int_large(self):
        assert roman_to_int("MMMCMXCIX") == 3999
        assert roman_to_int("MCMXCIV") == 1994

    def test_roman_to_int_lowercase(self):
        assert roman_to_int("iv") == 4

    def test_roman_to_int_invalid(self):
        with pytest.raises(ValueError):
            roman_to_int("ABC")

    def test_roundtrip(self):
        for n in [1, 5, 10, 50, 100, 500, 1000, 2024, 3999]:
            assert roman_to_int(int_to_roman(n)) == n


class TestFlattenDict:
    def test_simple_nested(self):
        assert flatten_dict({"a": {"b": 1}}) == {"a.b": 1}

    def test_deeply_nested(self):
        result = flatten_dict({"a": {"b": {"c": {"d": 1}}}})
        assert result == {"a.b.c.d": 1}

    def test_multiple_keys(self):
        d = {"a": {"b": 1, "c": 2}, "d": 3}
        result = flatten_dict(d)
        assert result == {"a.b": 1, "a.c": 2, "d": 3}

    def test_custom_separator(self):
        assert flatten_dict({"a": {"b": 1}}, sep="/") == {"a/b": 1}

    def test_empty_dict(self):
        assert flatten_dict({}) == {}

    def test_flat_dict_unchanged(self):
        d = {"a": 1, "b": 2}
        assert flatten_dict(d) == d


class TestUnflattenDict:
    def test_simple(self):
        assert unflatten_dict({"a.b": 1}) == {"a": {"b": 1}}

    def test_deeply_nested(self):
        result = unflatten_dict({"a.b.c.d": 1})
        assert result == {"a": {"b": {"c": {"d": 1}}}}

    def test_multiple_keys(self):
        d = {"a.b": 1, "a.c": 2, "d": 3}
        result = unflatten_dict(d)
        assert result == {"a": {"b": 1, "c": 2}, "d": 3}

    def test_custom_separator(self):
        assert unflatten_dict({"a/b": 1}, sep="/") == {"a": {"b": 1}}

    def test_empty_dict(self):
        assert unflatten_dict({}) == {}

    def test_roundtrip(self):
        original = {"a": {"b": 1, "c": {"d": 2}}, "e": 3}
        assert unflatten_dict(flatten_dict(original)) == original
