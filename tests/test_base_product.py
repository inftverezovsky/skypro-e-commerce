"""Общий абстрактный контракт продуктов."""

import inspect

import pytest

from src.base_product import BaseProduct
from src.product import Product
from tests.test_inheritance import make_products


def test_abstract_product_cannot_be_instantiated():
    """Общий продукт без реализации нельзя использовать вместо товара."""
    with pytest.raises(TypeError):
        BaseProduct()


def test_incomplete_product_cannot_be_instantiated():
    """Потомок должен реализовать общие операции, а не только объявить имя."""
    class IncompleteProduct(BaseProduct):
        pass

    with pytest.raises(TypeError):
        IncompleteProduct()


def test_all_concrete_products_implement_the_abstract_contract():
    """Все товары используют одну ABC, оставаясь конкретными классами."""
    assert issubclass(Product, BaseProduct)
    assert inspect.isabstract(BaseProduct)
    for product in make_products():
        assert isinstance(product, BaseProduct)
        assert not inspect.isabstract(type(product))
        assert product.price > 0
        assert isinstance(str(product), str)
        assert product + product == 2 * product.price * product.quantity
