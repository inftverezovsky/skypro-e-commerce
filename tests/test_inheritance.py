"""Ограничения операций с продуктами и наследниками."""

import itertools

import pytest

from src.category import Category
from src.lawn_grass import LawnGrass
from src.product import Product
from src.smartphone import Smartphone


class GamingPhone(Smartphone):
    """Еще один тип смартфона для проверки точного класса."""


def make_products():
    """Предоставить четыре самостоятельных типа продуктов."""
    return [
        Product("Item", "Basic", 100, 2),
        Smartphone("Phone", "Fast", 1200, 3, 95, "S23", 256, "Gray"),
        LawnGrass("Grass", "Strong", 450, 15, "USA", "5 days", "Green"),
        GamingPhone("Gaming", "Fast", 1500, 4, 99, "G", 512, "Black"),
    ]


@pytest.mark.parametrize(
    "left,right", list(itertools.permutations(range(4), 2))
)
def test_addition_rejects_different_exact_classes(left, right):
    """Любые два разных типа, в том числе родитель и потомок, несовместимы."""
    products = make_products()

    with pytest.raises(TypeError):
        products[left] + products[right]


@pytest.mark.parametrize("index", range(4))
def test_same_class_addition_uses_stock_values(index):
    """Одинаковые типы складываются, не теряя исходные остатки."""
    first = make_products()[index]
    second = make_products()[index]
    second.price = 10.5
    second.quantity = 2

    assert first + second == first.price * first.quantity + 21
    assert second.quantity == 2


@pytest.mark.parametrize("other", [None, "not a product", 42, object()])
def test_addition_rejects_non_products(other):
    """Не-продукт дает TypeError, а не случайный AttributeError."""
    with pytest.raises(TypeError):
        Product("Item", "Basic", 100, 2) + other


@pytest.mark.parametrize("invalid", [None, "text", 42, object(), Product])
def test_category_rejects_non_product_without_mutation(invalid):
    """Ошибочный аргумент не меняет ни список, ни общий счетчик."""
    category = Category("Items", "Mixed", [make_products()[0]])
    before = category.products
    count = Category.product_count

    with pytest.raises(TypeError):
        category.add_product(invalid)

    assert category.products == before
    assert Category.product_count == count


@pytest.mark.parametrize("index", range(4))
def test_category_accepts_products_and_indirect_subclasses(index):
    """Категория принимает любой настоящий Product, включая наследников."""
    category = Category("Items", "Mixed", [])
    product = make_products()[index]

    category.add_product(product)

    assert category.products == f"{product}\n"
    assert Category.product_count == 1


@pytest.mark.parametrize("index", [1, 2, 3])
def test_inherited_factory_preserves_concrete_product_type(index):
    """Фабрика подкласса принимает его дополнительные параметры."""
    original = make_products()[index]
    data = {key: value for key, value in vars(original).items()
            if key != "_Product__price"}
    data["price"] = original.price
    before = data.copy()

    created = type(original).new_product(data)

    assert type(created) is type(original)
    assert vars(created) == vars(original)
    assert data == before


def test_category_initialization_rejects_non_products_atomically():
    """Начальный список также не позволяет обойти проверку типа."""
    with pytest.raises(TypeError):
        Category("Items", "Mixed", [make_products()[0], "invalid"])

    assert Category.product_count == 0
    assert Category.category_count == 0


def test_category_owns_its_initial_list():
    """Изменение переданного списка не обходит контролируемое добавление."""
    products = [make_products()[0]]
    category = Category("Items", "Mixed", products)
    products.clear()

    assert category.products == "Item, 100 руб. Остаток: 2 шт.\n"
    assert Category.product_count == 1
