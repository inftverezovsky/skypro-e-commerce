"""Общий абстрактный интерфейс объектов, содержащих продукты."""

from abc import ABC, abstractmethod


class BaseProductContainer(ABC):
    """Общие операции заказа и категории без общей политики хранения."""

    @property
    @abstractmethod
    def products(self) -> str:
        """Вернуть строковое представление содержащихся продуктов."""

    @abstractmethod
    def add_product(self, product: object) -> None:
        """Добавить продукт с учетом ограничений конкретного контейнера."""

    @abstractmethod
    def __str__(self) -> str:
        """Представить контейнер для покупателя."""
