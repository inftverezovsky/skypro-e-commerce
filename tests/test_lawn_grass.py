"""Проверки газонной травы."""

from src.lawn_grass import LawnGrass
from src.product import Product


def test_lawn_grass_preserves_all_parameters():
    """Газонная трава содержит общие поля и три своих характеристики."""
    grass = LawnGrass("Grass", "Strong", 450.5, 15, "USA", "5 days", "Green")

    assert isinstance(grass, Product)
    assert tuple(getattr(grass, field, None) for field in (
        "name", "description", "price", "quantity", "country",
        "germination_period", "color",
    )) == ("Grass", "Strong", 450.5, 15, "USA", "5 days", "Green")
