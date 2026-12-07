"""Газонная трава интернет-магазина."""

from src.product import Product


class LawnGrass(Product):
    """Товар с характеристиками газонной травы."""

    def __init__(
        self, name: str, description: str, price: float, quantity: int,
        country: str, germination_period: str, color: str,
    ) -> None:
        """Создать газонную траву с указанными характеристиками."""
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color
