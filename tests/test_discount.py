import pytest
from datetime import date

from src.category import Category
from src.discount import Discount


class TestDiscountFromString:
    def test_valid_string_parses_correctly(self):
        discount = Discount.from_string("2015.11.11|0.7|電子")
        assert discount.apply_date == date(2015, 11, 11)
        assert discount.ratio == pytest.approx(0.7)
        assert discount.category == Category.ELECTRONICS

    def test_food_category_parses_correctly(self):
        discount = Discount.from_string("2025.06.01|0.9|食品")
        assert discount.category == Category.FOOD

    def test_empty_string_raises(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            Discount.from_string("")

    def test_missing_fields_raises(self):
        with pytest.raises(ValueError, match="Expected 3 fields"):
            Discount.from_string("2015.11.11|0.7")

    def test_invalid_date_format_raises(self):
        with pytest.raises(ValueError):
            Discount.from_string("2015-11-11|0.7|電子")

    def test_invalid_ratio_raises(self):
        with pytest.raises(ValueError):
            Discount.from_string("2015.11.11|abc|電子")

    def test_zero_ratio_raises(self):
        with pytest.raises(ValueError):
            Discount.from_string("2015.11.11|0|電子")

    def test_invalid_category_raises(self):
        with pytest.raises(ValueError):
            Discount.from_string("2015.11.11|0.7|不存在")
