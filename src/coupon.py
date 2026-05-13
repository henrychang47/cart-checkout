from datetime import date, datetime

from .utils import parse_positive_int


class Coupon:
    def __init__(self, expire_date: date, full_price: int, discount_price: int):
        self.expire_date: date = expire_date
        self.full_price: int = full_price
        self.discount_price: int = discount_price

    def check_discount_price(self, checkout_date: date, total_price: float) -> float:
        if checkout_date <= self.expire_date and total_price >= self.full_price:
            return self.discount_price

        return 0.0

    @classmethod
    def from_string(cls, coupon_info: str) -> "Coupon":
        if not coupon_info:
            raise ValueError("Coupon information cannot be empty.")
        parts = coupon_info.split()
        if len(parts) != 3:
            raise ValueError(f"Expected 3 fields, got {len(parts)}")

        try:
            expire_date = datetime.strptime(parts[0].strip(), "%Y.%m.%d").date()
        except ValueError:
            raise ValueError(f"Invalid date format '{parts[0]}', expected YYYY.MM.DD")

        full_price = parse_positive_int(parts[1].strip(), "full_price")
        discount_price = parse_positive_int(parts[2].strip(), "discount_price")

        return cls(
            expire_date=expire_date,
            full_price=full_price,
            discount_price=discount_price,
        )
