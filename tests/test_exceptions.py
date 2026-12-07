"""Ошибки при создании и добавлении товаров."""

import pytest

from src.category import Category
from src.exceptions import ZeroQuantityError
from src.lawn_grass import LawnGrass
from src.order import Order
from src.product import Product
from src.smartphone import Smartphone
from tests.test_inheritance import make_products

ZERO_MESSAGE = "Товар с нулевым количеством не может быть добавлен"


@pytest.mark.parametrize("cls,args", [
    (Product, ("Item", "Basic", 100, 0)),
    (Smartphone, ("Phone", "Fast", 1200, 0, 95, "S23", 256, "Gray")),
    (LawnGrass, ("Grass", "Strong", 450, 0, "USA", "5 days", "Green")),
])
def test_zero_stock_product_creation_fails_without_success_log(
    cls, args, capsys
):
    """Нулевой остаток прерывает конструктор до сообщения о создании."""
    with pytest.raises(ValueError, match=f"^{ZERO_MESSAGE}$"):
        cls(*args)

    assert capsys.readouterr().out == ""
    assert Category.product_count == 0
    assert Category.category_count == 0


def test_factory_obeys_zero_stock_constructor_rule(capsys):
    """Создание из словаря не обходит исключение конструктора."""
    data = {
        "name": "Item", "description": "Basic", "price": 100, "quantity": 0,
    }
    with pytest.raises(ValueError, match=f"^{ZERO_MESSAGE}$"):
        Product.new_product(data)
    assert data["quantity"] == 0
    assert capsys.readouterr().out == ""


def test_zero_quantity_exception_has_specific_message():
    """Пользовательское исключение само содержит понятную причину отказа."""
    error = ZeroQuantityError()
    assert isinstance(error, ValueError)
    assert str(error) == ZERO_MESSAGE


@pytest.mark.parametrize("index", range(4))
def test_category_handles_zero_stock_without_adding_it(index, capsys):
    """Исчерпанный товар дает сообщение и не меняет позиции/счетчики."""
    product = make_products()[index]
    product.quantity = 0
    category = Category("Items", "Mixed", [Product("Existing", "Basic", 1, 2)])
    before = category.products
    capsys.readouterr()

    assert category.add_product(product) is None

    assert category.products == before
    assert Category.product_count == 1
    assert capsys.readouterr().out.splitlines() == [
        ZERO_MESSAGE, "Обработка добавления товара завершена",
    ]


def test_category_announces_success_and_completion(capsys):
    """Успешное добавление печатает успех, затем завершение обработки."""
    category = Category("Items", "Mixed", [])
    product = Product("Item", "Basic", 100, 2)
    capsys.readouterr()

    category.add_product(product)

    assert Category.product_count == 1
    assert capsys.readouterr().out.splitlines() == [
        "Товар добавлен", "Обработка добавления товара завершена",
    ]


def test_category_always_announces_completion_on_wrong_type(capsys):
    """Даже непрехваченный TypeError выполняет finally без сообщения успеха."""
    category = Category("Items", "Mixed", [])
    with pytest.raises(TypeError):
        category.add_product("invalid")
    assert category.products == ""
    assert Category.product_count == 0
    assert capsys.readouterr().out == "Обработка добавления товара завершена\n"


def test_initial_category_list_cannot_bypass_zero_stock_handling(capsys):
    """Конструктор также добавляет товары через проверенный метод."""
    available = Product("Available", "Basic", 100, 2)
    exhausted = Product("Exhausted", "Basic", 200, 1)
    exhausted.quantity = 0
    capsys.readouterr()

    category = Category("Items", "Mixed", [available, exhausted])

    assert category.products == f"{available}\n"
    assert Category.product_count == 1
    assert Category.category_count == 1
    assert capsys.readouterr().out.splitlines() == [
        "Товар добавлен", "Обработка добавления товара завершена",
        ZERO_MESSAGE, "Обработка добавления товара завершена",
    ]


@pytest.mark.parametrize("index", range(4))
def test_order_handles_zero_stock_without_creating_purchase(index, capsys):
    """После исчерпанного товара заказ остается пустым и пригодным к работе."""
    product = make_products()[index]
    product.quantity = 0
    order = Order(quantity=2)
    capsys.readouterr()

    assert order.add_product(product) is None

    assert order.product is None
    assert order.total_price == 0
    assert order.products == ""
    assert capsys.readouterr().out.splitlines() == [
        ZERO_MESSAGE, "Обработка добавления товара завершена",
    ]

    product.quantity = 3
    order.add_product(product)
    assert order.product is product
    assert order.total_price == 2 * product.price


def test_order_announces_success_and_completion(capsys):
    """Конструктор заказа использует тот же путь успешного добавления."""
    product = Product("Item", "Basic", 100, 2)
    capsys.readouterr()

    order = Order(product, 2)

    assert order.total_price == 200
    assert capsys.readouterr().out.splitlines() == [
        "Товар добавлен", "Обработка добавления товара завершена",
    ]


def test_order_always_announces_completion_on_wrong_type(capsys):
    """finally выполняется при TypeError, заказ не изменяется."""
    order = Order(quantity=2)
    with pytest.raises(TypeError):
        order.add_product("invalid")
    assert order.product is None
    assert order.total_price == 0
    assert capsys.readouterr().out == "Обработка добавления товара завершена\n"


def test_order_constructor_handles_already_exhausted_product(capsys):
    """Нулевой остаток не создает частичную покупку через конструктор."""
    product = Product("Item", "Basic", 100, 2)
    product.quantity = 0
    capsys.readouterr()
    order = Order(product, 1)
    assert order.product is None
    assert order.total_price == 0
    assert capsys.readouterr().out.splitlines() == [
        ZERO_MESSAGE, "Обработка добавления товара завершена",
    ]


@pytest.mark.parametrize("filled", [False, True])
def test_order_finally_runs_for_other_value_errors(filled, capsys):
    """Полный заказ и недостаточный остаток не обходят finally."""
    product = Product("Item", "Basic", 100, 2)
    order = Order(product if filled else None, 2)
    other = Product("Other", "Basic", 200, 1)
    capsys.readouterr()

    with pytest.raises(ValueError):
        order.add_product(other)

    assert order.product is (product if filled else None)
    assert order.total_price == (200 if filled else 0)
    assert capsys.readouterr().out == "Обработка добавления товара завершена\n"
