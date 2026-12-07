"""Смартфоны интернет-магазина."""

from src.product import Product


class Smartphone(Product):
    """Товар с характеристиками смартфона."""

    _repr_fields = Product._repr_fields + (
        "efficiency", "model", "memory", "color",
    )

    def __init__(
        self, name: str, description: str, price: float, quantity: int,
        efficiency: float, model: str, memory: int, color: str,
    ) -> None:
        """Создать смартфон с указанными характеристиками."""
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
        super().__init__(name, description, price, quantity)
