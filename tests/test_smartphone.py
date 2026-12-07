"""Проверки смартфонов."""

from src.product import Product
from src.smartphone import Smartphone


def test_smartphone_preserves_all_parameters():
    """Смартфон содержит общие поля товара и четыре своих характеристики."""
    phone = Smartphone("Phone", "Fast", 1200, 3, 95.5, "S23", 256, "Gray")

    assert isinstance(phone, Product)
    assert tuple(getattr(phone, field, None) for field in (
        "name", "description", "price", "quantity", "efficiency",
        "model", "memory", "color",
    )) == ("Phone", "Fast", 1200, 3, 95.5, "S23", 256, "Gray")
