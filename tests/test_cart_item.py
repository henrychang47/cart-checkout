from datetime import date

import pytest

from src.cart_item import CartItem
from src.category import Category
from src.discount import Discount


class TestCartItemConstruction:
    def test_known_product_gets_correct_category(self):
        item = CartItem(product_name="ipad", quantity=1, price=999.0)
        assert item.category == Category.ELECTRONICS

    def test_unknown_product_gets_other_category(self):
        item = CartItem(product_name="未知商品", quantity=1, price=10.0)
        assert item.category == Category.OTHER

    def test_discount_is_none_by_default(self):
        item = CartItem(product_name="麵包", quantity=2, price=9.0)
        assert item.discount is None


class TestCartItemFinalPrice:
    def test_final_price_without_discount(self):
        item = CartItem(product_name="麵包", quantity=3, price=10.0)
        assert item.final_price() == pytest.approx(30.0)

    def test_final_price_with_discount(self):
        item = CartItem(product_name="麵包", quantity=2, price=100.0)
        item.discount = Discount(
            apply_date=date(2025, 11, 11),
            category=Category.FOOD,
            ratio=0.8,
        )
        assert item.final_price() == pytest.approx(160.0)

    def test_final_price_quantity_one(self):
        item = CartItem(product_name="ipad", quantity=1, price=2399.0)
        assert item.final_price() == pytest.approx(2399.0)


class TestCartItemFromString:
    def test_valid_string_parses_correctly(self):
        item = CartItem.from_string("1*ipad:2399.00")
        assert item.product_name == "ipad"
        assert item.quantity == 1
        assert item.price == pytest.approx(2399.0)

    def test_empty_string_raises(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            CartItem.from_string("")

    def test_missing_fields_raises(self):
        with pytest.raises(ValueError, match="Expected 3 fields"):
            CartItem.from_string("ipad 1")

    def test_non_integer_quantity_raises(self):
        with pytest.raises(ValueError):
            CartItem.from_string("ipad abc 999.0")

    def test_non_number_price_raises(self):
        with pytest.raises(ValueError):
            CartItem.from_string("ipad 1 abc")

    def test_zero_quantity_raises(self):
        with pytest.raises(ValueError):
            CartItem.from_string("ipad 0 999.0")

    def test_negative_price_raises(self):
        with pytest.raises(ValueError):
            CartItem.from_string("ipad 1 -100.0")
