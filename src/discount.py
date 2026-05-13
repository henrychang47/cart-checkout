from datetime import date

from .category import Category
from .utils import parse_date, parse_positive_float


class Discount:
    def __init__(self, apply_date: date, category: Category, ratio: float):
        if not (0 < ratio < 1):
            raise ValueError(
                f"Discount ratio must be between 0 and 1 exclusive, got {ratio}"
            )
        self.apply_date: date = apply_date
        self.category: Category = category
        self.ratio: float = ratio

    @classmethod
    def from_string(cls, discount_info: str) -> "Discount":
        if not discount_info:
            raise ValueError("Discount information cannot be empty.")
        parts = discount_info.split("|")
        if len(parts) != 3:
            raise ValueError(f"Expected 3 fields, got {len(parts)}")

        apply_date = parse_date(parts[0].strip())
        ratio = parse_positive_float(parts[1].strip(), "discount")
        category = Category(parts[2].strip())

        return cls(apply_date=apply_date, category=category, ratio=ratio)
