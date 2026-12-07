"""Категории товаров интернет-магазина."""

from src.base_product_container import BaseProductContainer
from src.product import Product


class Category(BaseProductContainer):
    """Категория товаров с общими счетчиками."""

    category_count: int = 0
    product_count: int = 0

    def __init__(
        self, name: str, description: str, products: list[Product]
    ) -> None:
        """Создать категорию с переданным списком товаров."""
        if any(not isinstance(product, Product) for product in products):
            raise TypeError("В категорию можно добавить только продукт")
        self.name = name
        self.description = description
        self.__products = list(products)
        Category.category_count += 1
        Category.product_count += len(products)

    def __str__(self) -> str:
        """Вернуть название категории и суммарный остаток ее товаров."""
        quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {quantity} шт."

    def add_product(self, product: object) -> None:
        """Добавить Product или его наследника, отклонить прочие объекты."""
        if not isinstance(product, Product):
            raise TypeError("В категорию можно добавить только продукт")
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Вернуть описание каждого товара с переводом строки в конце."""
        return "".join(f"{product}\n" for product in self.__products)
