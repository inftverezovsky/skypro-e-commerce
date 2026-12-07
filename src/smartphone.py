"""Смартфоны интернет-магазина."""

from src.product import Product


class Smartphone(Product):
    """Товар с характеристиками смартфона."""

    def __init__(
        self, name: str, description: str, price: float, quantity: int,
        efficiency: float, model: str, memory: int, color: str,
    ) -> None:
        """Создать смартфон с указанными характеристиками."""
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
