import re

from .category import Category, get_category_by_product_name
from .discount import Discount
from .utils import parse_positive_float, parse_positive_int


class CartItem:
    def __init__(self, product_name: str, quantity: int, price: float):
        self.product_name: str = product_name
        self.quantity: int = quantity
        self.price: float = price
        self.category: Category = get_category_by_product_name(product_name)
        self.discount: Discount | None = None

    def final_price(self) -> float:
        result = self.price * self.quantity

        return result if self.discount is None else (result * self.discount.ratio)

    @classmethod
    def from_string(cls, item_info: str) -> "CartItem":
        if not item_info:
            raise ValueError("Item information cannot be empty.")

        parts = re.split(r"[*:]", item_info)
        if len(parts) != 3:
            raise ValueError(f"Expected 3 fields, got {len(parts)}")

        quantity = parse_positive_int(parts[0].strip(), "quantity")
        product_name = parts[1].strip()
        price = parse_positive_float(parts[2].strip(), "price")

        return cls(product_name=product_name, quantity=quantity, price=price)
