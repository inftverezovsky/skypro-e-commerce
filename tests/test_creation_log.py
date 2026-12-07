"""Печать параметров при создании продукта."""

import pytest

from src.creation_log_mixin import CreationLogMixin
from src.lawn_grass import LawnGrass
from src.product import Product
from src.smartphone import Smartphone


@pytest.mark.parametrize("cls,args,expected", [
    (Product, ("Item", "Description", 1200, 10),
     "Product('Item', 'Description', 1200, 10)"),
    (Smartphone, ("Phone", "Fast", 1200, 3, 95, "S23", 256, "Gray"),
     "Smartphone('Phone', 'Fast', 1200, 3, 95, 'S23', 256, 'Gray')"),
    (LawnGrass, ("Grass", "Strong", 450, 15, "USA", "5 days", "Green"),
     "LawnGrass('Grass', 'Strong', 450, 15, 'USA', '5 days', 'Green')"),
])
def test_creation_prints_actual_class_and_all_parameters(
    cls, args, expected, capsys
):
    """Единственный лог включает собственные и унаследованные параметры."""
    product = cls(*args)

    assert capsys.readouterr().out == expected + "\n"
    assert repr(product) == expected


def test_keyword_factory_creation_is_logged_once(capsys):
    """Вызов фабрики с именованными полями использует тот же миксин."""
    product = Product.new_product({
        "quantity": 2, "price": 19.5, "description": "Quoted ' value",
        "name": "Cable",
    })

    assert capsys.readouterr().out == repr(product) + "\n"
    assert repr(product) == (
        """Product('Cable', "Quoted ' value", 19.5, 2)"""
    )


def test_logging_mixin_is_reusable_without_product(capsys):
    """Миксин не зависит от Product и не дублирует данные объекта."""
    class Entry(CreationLogMixin):
        _repr_fields = ("value",)

        def __init__(self, value):
            self.value = value
            super().__init__()

    entry = Entry("example")
    assert capsys.readouterr().out == "Entry('example')\n"
    assert vars(entry) == {"value": "example"}
    entry.value = "changed"
    assert repr(entry) == "Entry('changed')"
