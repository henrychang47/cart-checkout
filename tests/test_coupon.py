import pytest
from datetime import date

from src.coupon import Coupon


class TestCouponCheckDiscountPrice:
    def setup_method(self):
        self.coupon = Coupon(
            expire_date=date(2025, 12, 31),
            full_price=1000,
            discount_price=100,
        )

    def test_applies_on_expiry_date_with_exact_threshold(self):
        assert self.coupon.check_discount_price(date(2025, 12, 31), 1000) == 100

    def test_applies_before_expiry_with_total_above_threshold(self):
        assert self.coupon.check_discount_price(date(2025, 6, 1), 1500) == 100

    def test_returns_zero_after_expiry(self):
        assert self.coupon.check_discount_price(date(2026, 1, 1), 1500) == 0

    def test_returns_zero_when_total_below_threshold(self):
        assert self.coupon.check_discount_price(date(2025, 12, 31), 999) == 0

    def test_returns_zero_when_total_just_below_threshold(self):
        assert self.coupon.check_discount_price(date(2025, 12, 31), 999.99) == 0


class TestCouponFromString:
    def test_valid_string_parses_fields_correctly(self):
        coupon = Coupon.from_string("2025.12.31 1000 100")
        assert coupon.expire_date == date(2025, 12, 31)
        assert coupon.full_price == 1000
        assert coupon.discount_price == 100

    def test_empty_string_raises(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            Coupon.from_string("")

    def test_missing_fields_raises(self):
        with pytest.raises(ValueError, match="Expected 3 fields"):
            Coupon.from_string("2025.12.31 1000")

    def test_too_many_fields_raises(self):
        with pytest.raises(ValueError, match="Expected 3 fields"):
            Coupon.from_string("2025.12.31 1000 100 extra")

    def test_invalid_date_format_raises(self):
        with pytest.raises(ValueError, match="Invalid date format"):
            Coupon.from_string("2025-12-31 1000 100")

    def test_non_integer_full_price_raises(self):
        with pytest.raises(ValueError):
            Coupon.from_string("2025.12.31 abc 100")

    def test_non_integer_discount_price_raises(self):
        with pytest.raises(ValueError):
            Coupon.from_string("2025.12.31 1000 abc")

    def test_zero_full_price_raises(self):
        with pytest.raises(ValueError):
            Coupon.from_string("2025.12.31 0 100")
