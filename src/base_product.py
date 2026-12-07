"""Общий абстрактный контракт продуктов."""

from abc import ABC, abstractmethod
from typing import Any


class BaseProduct(ABC):
    """Обязательные свойства и операции каждого продукта."""

    name: str
    description: str
    quantity: int

    @classmethod
    @abstractmethod
    def new_product(cls, product_data: dict[str, Any]) -> "BaseProduct":
        """Создать конкретный продукт по его параметрам."""

    @property
    @abstractmethod
    def price(self) -> float:
        """Вернуть цену продукта."""

    @price.setter
    @abstractmethod
    def price(self, new_price: float) -> None:
        """Установить допустимую цену продукта."""

    @abstractmethod
    def __str__(self) -> str:
        """Представить продукт для покупателя."""

    @abstractmethod
    def __add__(self, other: object) -> float:
        """Вернуть стоимость совместимых товарных запасов."""
