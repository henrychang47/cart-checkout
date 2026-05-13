from datetime import date

from .cart_item import CartItem
from .coupon import Coupon
from .discount import Discount


class Cart:
    def __init__(self):
        self.items: list[CartItem] = []
        self.checkout_date: date

    def add_item(self, cart_item: CartItem):
        self.items.append(cart_item)

    def apply_discount(self, discount: Discount):
        if discount.apply_date != self.checkout_date:
            return

        for cart_item in self.items:
            if cart_item.category == discount.category:
                cart_item.discount = discount

    def calculate_total_price(self, coupon: Coupon | None) -> float:
        total_price = 0.0

        for cart_item in self.items:
            total_price += cart_item.final_price()

        if coupon:
            coupon_discount_price = coupon.check_discount_price(
                self.checkout_date, total_price
            )
            total_price -= coupon_discount_price

        return max(total_price, 0.0)
