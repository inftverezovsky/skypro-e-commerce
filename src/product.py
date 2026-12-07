"""Товар интернет-магазина."""

from typing import Any, TypeVar

from src.base_product import BaseProduct
from src.creation_log_mixin import CreationLogMixin

TProduct = TypeVar("TProduct", bound="Product")


class Product(CreationLogMixin, BaseProduct):
    """Товар с названием, описанием, ценой и остатком."""

    _repr_fields: tuple[str, ...] = (
        "name", "description", "price", "quantity",
    )

    def __init__(
        self, name: str, description: str, price: float, quantity: int
    ) -> None:
        """Создать товар по переданным параметрам."""
        if quantity == 0:
            raise ValueError(
                "Товар с нулевым количеством не может быть добавлен"
            )
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity
        super().__init__()

    def __str__(self) -> str:
        """Вернуть название, цену и остаток товара."""
        return (
            f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."
        )

    def __add__(self, other: object) -> float:
        """Сложить стоимость запасов товаров одного точного класса."""
        if not isinstance(other, Product) or type(self) is not type(other):
            raise TypeError("Можно складывать только товары одного класса")
        return self.price * self.quantity + other.price * other.quantity

    @classmethod
    def new_product(
        cls: type[TProduct], product_data: dict[str, Any]
    ) -> TProduct:
        """Создать товар конкретного класса из словаря его параметров."""
        return cls(**product_data)

    @property
    def price(self) -> float:
        """Вернуть текущую цену товара."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Обновить цену, только если новое значение положительно."""
        if new_price > 0:
            self.__price = new_price
        else:
            print("Цена не должна быть нулевая или отрицательная")
