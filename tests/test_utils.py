import pytest
from datetime import date

from src.utils import parse_date, parse_positive_float, parse_positive_int


class TestParseDate:
    def test_valid_date(self):
        assert parse_date("2025.11.11") == date(2025, 11, 11)

    def test_invalid_separator_raises(self):
        with pytest.raises(ValueError):
            parse_date("2025-11-11")

    def test_invalid_month_raises(self):
        with pytest.raises(ValueError):
            parse_date("2025.13.01")


class TestParsePositiveInt:
    def test_valid_value(self):
        assert parse_positive_int("100", "quantity") == 100

    def test_zero_raises(self):
        with pytest.raises(ValueError, match="must be positive"):
            parse_positive_int("0", "quantity")

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="must be positive"):
            parse_positive_int("-1", "quantity")

    def test_non_integer_raises(self):
        with pytest.raises(ValueError, match="must be an integer"):
            parse_positive_int("abc", "quantity")

    def test_float_string_raises(self):
        with pytest.raises(ValueError, match="must be an integer"):
            parse_positive_int("1.5", "quantity")


class TestParsePositiveFloat:
    def test_valid_float(self):
        assert parse_positive_float("3.14", "price") == pytest.approx(3.14)

    def test_integer_string(self):
        assert parse_positive_float("100", "price") == 100.0

    def test_zero_raises(self):
        with pytest.raises(ValueError, match="must be positive"):
            parse_positive_float("0", "price")

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="must be positive"):
            parse_positive_float("-1.5", "price")

    def test_non_number_raises(self):
        with pytest.raises(ValueError, match="must be a number"):
            parse_positive_float("abc", "price")
