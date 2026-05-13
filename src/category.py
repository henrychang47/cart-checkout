from enum import Enum


class Category(str, Enum):
    ELECTRONICS = "電子"
    FOOD = "食品"
    HOUSEHOLD = "日用品"
    ALCOHOL = "酒類"
    OTHER = "其他"


products_dict: dict[Category, set[str]] = {
    Category.ELECTRONICS: {"ipad", "iphone", "顯示器", "筆記型電腦", "鍵盤"},
    Category.FOOD: {"麵包", "餅乾", "蛋糕", "牛肉", "魚", "蔬菜"},
    Category.HOUSEHOLD: {"餐巾紙", "收納箱", "咖啡杯", "雨傘"},
    Category.ALCOHOL: {"啤酒", "白酒", "伏特加"},
}


def get_category_by_product_name(product_name: str) -> Category:
    for category_value, products in products_dict.items():
        if product_name in products:
            return category_value

    return Category.OTHER
