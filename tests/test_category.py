import pytest

from src.category import Category, get_category_by_product_name


class TestGetCategoryByProductName:
    @pytest.mark.parametrize(
        "product", ["ipad", "iphone", "顯示器", "筆記型電腦", "鍵盤"]
    )
    def test_electronics_products(self, product):
        assert get_category_by_product_name(product) == Category.ELECTRONICS

    @pytest.mark.parametrize("product", ["麵包", "餅乾", "蛋糕", "牛肉", "魚", "蔬菜"])
    def test_food_products(self, product):
        assert get_category_by_product_name(product) == Category.FOOD

    @pytest.mark.parametrize("product", ["餐巾紙", "收納箱", "咖啡杯", "雨傘"])
    def test_household_products(self, product):
        assert get_category_by_product_name(product) == Category.HOUSEHOLD

    @pytest.mark.parametrize("product", ["啤酒", "白酒", "伏特加"])
    def test_alcohol_products(self, product):
        assert get_category_by_product_name(product) == Category.ALCOHOL

    def test_unknown_product_returns_other(self):
        assert get_category_by_product_name("unknown_product") == Category.OTHER

    def test_empty_string_returns_other(self):
        assert get_category_by_product_name("") == Category.OTHER
