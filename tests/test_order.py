"""Проверки заказа одной товарной позиции."""

import pytest

from src.category import Category
from src.order import Order
from tests.test_inheritance import make_products


@pytest.mark.parametrize("index", range(4))
def test_order_keeps_one_product_purchased_quantity_and_total(index):
    """Стоимость использует купленное количество, не весь складской запас."""
    product = make_products()[index]
    stock = product.quantity
    order = Order(product, 2)

    assert getattr(order, "product", None) is product
    assert order.quantity == 2
    assert order.total_price == product.price * 2
    assert product.quantity == stock
    assert Category.product_count == 0


@pytest.mark.parametrize("invalid", ["text", 42, object(), []])
def test_order_rejects_non_product(invalid):
    """Заказ нельзя создать для строки, списка или другого не-продукта."""
    with pytest.raises(TypeError):
        Order(invalid, 1)


@pytest.mark.parametrize("quantity", [0, -1, 1.5, True, "2"])
def test_order_requires_positive_integer_purchase_quantity(quantity):
    """Купленное количество — положительное целое, не bool или дробь."""
    with pytest.raises(ValueError):
        Order(make_products()[0], quantity)


def test_order_rejects_insufficient_stock():
    """Заказать больше текущего остатка невозможно."""
    with pytest.raises(ValueError, match="Недостаточно товара"):
        Order(make_products()[0], 3)
