import pytest
from datetime import date

from src.cart import Cart
from src.cart_item import CartItem
from src.category import Category
from src.coupon import Coupon
from src.discount import Discount


@pytest.fixture
def cart_with_items():
    cart = Cart()
    cart.checkout_date = date(2025, 11, 11)
    cart.add_item(CartItem(product_name="ipad", quantity=1, price=2399.0))
    cart.add_item(CartItem(product_name="麵包", quantity=5, price=9.0))
    return cart


class TestCartAddItem:
    def test_add_item_increases_item_count(self):
        cart = Cart()
        cart.add_item(CartItem(product_name="ipad", quantity=1, price=999.0))
        assert len(cart.items) == 1

    def test_add_multiple_items(self):
        cart = Cart()
        cart.add_item(CartItem(product_name="ipad", quantity=1, price=999.0))
        cart.add_item(CartItem(product_name="麵包", quantity=2, price=9.0))
        assert len(cart.items) == 2


class TestCartApplyDiscount:
    def test_discount_applied_to_matching_category_on_matching_date(self, cart_with_items):
        discount = Discount(
            apply_date=date(2025, 11, 11),
            category=Category.ELECTRONICS,
            ratio=0.8,
        )
        cart_with_items.apply_discount(discount)
        ipad = cart_with_items.items[0]
        assert ipad.discount is discount

    def test_discount_not_applied_on_wrong_date(self, cart_with_items):
        discount = Discount(
            apply_date=date(2025, 11, 12),
            category=Category.ELECTRONICS,
            ratio=0.8,
        )
        cart_with_items.apply_discount(discount)
        ipad = cart_with_items.items[0]
        assert ipad.discount is None

    def test_discount_not_applied_to_different_category(self, cart_with_items):
        discount = Discount(
            apply_date=date(2025, 11, 11),
            category=Category.ALCOHOL,
            ratio=0.8,
        )
        cart_with_items.apply_discount(discount)
        ipad = cart_with_items.items[0]
        bread = cart_with_items.items[1]
        assert ipad.discount is None
        assert bread.discount is None


class TestCartCalculateTotalPrice:
    def test_total_price_without_coupon(self, cart_with_items):
        # ipad: 1 * 2399.0 = 2399.0, bread: 5 * 9.0 = 45.0 → total = 2444.0
        assert cart_with_items.calculate_total_price(None) == pytest.approx(2444.0)

    def test_total_price_with_discount_applied(self, cart_with_items):
        discount = Discount(
            apply_date=date(2025, 11, 11),
            category=Category.ELECTRONICS,
            ratio=0.8,
        )
        cart_with_items.apply_discount(discount)
        # ipad: 2399.0 * 0.8 = 1919.2, bread: 45.0 → total = 1964.2
        assert cart_with_items.calculate_total_price(None) == pytest.approx(1964.2)

    def test_coupon_deducted_when_total_meets_threshold(self, cart_with_items):
        coupon = Coupon(
            expire_date=date(2025, 12, 31),
            full_price=2000,
            discount_price=200,
        )
        # total = 2444.0 >= 2000 → apply coupon → 2444.0 - 200 = 2244.0
        assert cart_with_items.calculate_total_price(coupon) == pytest.approx(2244.0)

    def test_coupon_not_applied_when_total_below_threshold(self, cart_with_items):
        coupon = Coupon(
            expire_date=date(2025, 12, 31),
            full_price=3000,
            discount_price=200,
        )
        assert cart_with_items.calculate_total_price(coupon) == pytest.approx(2444.0)

    def test_coupon_not_applied_when_expired(self, cart_with_items):
        coupon = Coupon(
            expire_date=date(2025, 11, 10),
            full_price=1000,
            discount_price=200,
        )
        assert cart_with_items.calculate_total_price(coupon) == pytest.approx(2444.0)

    def test_total_price_never_goes_below_zero(self):
        cart = Cart()
        cart.checkout_date = date(2025, 11, 11)
        cart.add_item(CartItem(product_name="麵包", quantity=1, price=9.0))
        coupon = Coupon(
            expire_date=date(2025, 12, 31),
            full_price=1,
            discount_price=9999,
        )
        assert cart.calculate_total_price(coupon) == pytest.approx(0.0)
