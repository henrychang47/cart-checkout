import re
import sys

from src.cart import Cart
from src.cart_item import CartItem
from src.coupon import Coupon
from src.discount import Discount
from src.utils import parse_date


def read_input() -> str:
    if len(sys.argv) != 2:
        print("Usage: python checkout.py <input_file>")
        sys.exit(1)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: file not found: {sys.argv[1]}")
        sys.exit(1)


def main():
    content = read_input()
    cart: Cart = Cart()
    discounts: list[Discount] = []
    coupon: Coupon | None = None

    for line in content.splitlines():
        if re.match(r"^.+\|.+\|.+$", line):
            discounts.append(Discount.from_string(line))
        elif re.match(r"^\d+\*.+:.+$", line):
            cart.add_item(CartItem.from_string(line))
        elif re.match(r"^\d+\.\d+\.\d+$", line):
            cart.checkout_date = parse_date(line)
        elif re.match(r"^.+\s.+\s.+$", line):
            coupon = Coupon.from_string(line)

    for discount in discounts:
        cart.apply_discount(discount)

    total_price = cart.calculate_total_price(coupon)
    print(f"{total_price:.2f}")


if __name__ == "__main__":
    main()
