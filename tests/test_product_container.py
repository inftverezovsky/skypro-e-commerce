"""Общий контракт заказа и категории."""

import pytest

from src.base_product_container import BaseProductContainer
from src.category import Category
from src.order import Order
from src.product import Product


def test_abstract_container_cannot_be_instantiated():
    """Общий контейнер без реализации нельзя создать."""
    with pytest.raises(TypeError):
        BaseProductContainer()


def test_order_and_category_share_product_container_contract():
    """Оба класса реализуют общий интерфейс, а не случайный набор имен."""
    assert issubclass(Order, BaseProductContainer)
    assert issubclass(Category, BaseProductContainer)
    product = Product("Item", "Basic", 100, 4)
    containers = [Category("Items", "Mixed", []), Order(quantity=2)]
    for container in containers:
        assert container.products == ""
        container.add_product(product)
        assert container.products == f"{product}\n"
        assert isinstance(str(container), str)


def test_order_only_accepts_one_product_without_replacing_it():
    """Вторая позиция не заменяет первую и не меняет итоговую стоимость."""
    first = Product("First", "Basic", 100, 4)
    order = Order(first, 2)
    with pytest.raises(ValueError, match="только один товар"):
        order.add_product(Product("Second", "Basic", 500, 9))

    assert order.product is first
    assert order.quantity == 2
    assert order.total_price == 200


def test_empty_order_can_be_filled_after_invalid_addition():
    """Отказ не оставляет частично заполненный заказ."""
    order = Order(quantity=2)
    assert order.product is None
    assert order.total_price == 0
    assert str(order) == "Пустой заказ"
    with pytest.raises(TypeError):
        order.add_product("invalid")
    with pytest.raises(ValueError, match="Недостаточно товара"):
        order.add_product(Product("Few", "Basic", 100, 1))
    assert order.product is None
    assert order.total_price == 0

    order.add_product(Product("Enough", "Basic", 100, 3))
    assert str(order) == "Enough, куплено: 2 шт., итого: 200 руб."


@pytest.mark.parametrize("field,value", [
    ("product", None), ("quantity", 9), ("total_price", 0),
])
def test_order_purchase_fields_are_read_only(field, value):
    """Покупку нельзя рассогласовать прямым присваиванием одного поля."""
    order = Order(Product("Item", "Basic", 100, 4), 2)
    with pytest.raises(AttributeError):
        setattr(order, field, value)
    assert order.total_price == 200


def test_order_keeps_purchase_total_after_catalog_price_changes():
    """Сумма уже оформленного заказа не меняется вместе с каталогом."""
    product = Product("Item", "Basic", 100, 4)
    order = Order(product, 2)
    product.price = 500

    assert order.total_price == 200
