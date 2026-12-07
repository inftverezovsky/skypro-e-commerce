"""Заказ одной товарной позиции."""

from src.base_product_container import BaseProductContainer
from src.exceptions import ZeroQuantityError
from src.product import Product


class Order(BaseProductContainer):
    """Одна позиция, купленное количество и зафиксированная сумма покупки."""

    def __init__(self, product: object = None, quantity: int = 1) -> None:
        """Создать заказ или пустой заказ для последующего добавления."""
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise ValueError("Количество покупки должно быть целым числом")
        if quantity <= 0:
            raise ValueError("Количество покупки должно быть положительным")
        self.__product: Product | None = None
        self.__quantity = quantity
        self.__total_price: float = 0.0
        if product is not None:
            self.add_product(product)

    @property
    def product(self) -> Product | None:
        """Вернуть единственный товар либо None для пустого заказа."""
        return self.__product

    @property
    def quantity(self) -> int:
        """Вернуть купленное количество, а не остаток товара."""
        return self.__quantity

    @property
    def total_price(self) -> float:
        """Вернуть сумму, зафиксированную в момент добавления товара."""
        return self.__total_price

    @property
    def products(self) -> str:
        """Представить единственную позицию через общий интерфейс."""
        return f"{self.__product}\n" if self.__product is not None else ""

    def add_product(self, product: object) -> None:
        """Добавить одну позицию либо сообщить о нулевом остатке."""
        try:
            if not isinstance(product, Product):
                raise TypeError("В заказ можно добавить только продукт")
            if product.quantity == 0:
                raise ZeroQuantityError()
            if self.__product is not None:
                raise ValueError("В заказе может быть только один товар")
            if self.quantity > product.quantity:
                raise ValueError("Недостаточно товара на складе")
            self.__product = product
            self.__total_price = product.price * self.quantity
        except ZeroQuantityError as error:
            print(error)
        else:
            print("Товар добавлен")
        finally:
            print("Обработка добавления товара завершена")

    def __str__(self) -> str:
        """Показать приобретенный товар, количество и сумму покупки."""
        if self.__product is None:
            return "Пустой заказ"
        return (
            f"{self.__product.name}, куплено: {self.quantity} шт., "
            f"итого: {self.total_price} руб."
        )
