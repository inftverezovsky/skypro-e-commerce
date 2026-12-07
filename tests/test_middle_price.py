"""Средняя цена позиций, а не средняя стоимость складских остатков."""

import pytest

from src.category import Category
from src.product import Product


def test_middle_price_uses_prices_not_stock_quantities():
    """Разные остатки не меняют вес каждой товарной позиции."""
    first = Product("First", "Basic", 100, 1)
    second = Product("Second", "Basic", 200, 99)
    category = Category("Items", "Mixed", [first, second])
    assert category.middle_price() == (100 + 200) / 2

    first.price = 300
    assert category.middle_price() == (300 + 200) / 2

    category.add_product(Product("Third", "Basic", 50, 1000))
    assert category.middle_price() == pytest.approx((300 + 200 + 50) / 3)
    assert Category.product_count == 3


def test_middle_price_of_single_fractional_price():
    """Единственный товар сохраняет цену без округления или веса остатка."""
    category = Category("Item", "Single", [Product("One", "Basic", 0.01, 50)])
    assert category.middle_price() == 0.01


def test_middle_price_of_empty_category_returns_zero():
    """Деление на ноль обработано, категория остается работоспособной."""
    category = Category("Empty", "No products", [])
    assert category.middle_price() == 0
    assert Category.product_count == 0

    category.add_product(Product("One", "Basic", 15.5, 2))
    assert category.middle_price() == 15.5
