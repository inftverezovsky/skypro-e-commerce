"""Буквальные структурные критерии задания, отдельно от покрытия."""

import ast
import inspect
import textwrap

from src.base_product import BaseProduct
from src.base_product_container import BaseProductContainer
from src.category import Category
from src.creation_log_mixin import CreationLogMixin
from src.lawn_grass import LawnGrass
from src.order import Order
from src.product import Product
from src.smartphone import Smartphone


def calls_in(method):
    """Получить имена непосредственных вызовов из AST метода."""
    tree = ast.parse(textwrap.dedent(inspect.getsource(method)))
    return {node.func.id for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)}


def test_exact_type_function_is_used_for_addition():
    """Критерий требует именно type(), не только isinstance()."""
    assert "type" in calls_in(Product.__add__)


def test_category_uses_instance_or_subclass_check():
    """Критерий ограничений добавления проверен отдельно."""
    assert calls_in(Category.add_product) & {"isinstance", "issubclass"}


def test_specialized_products_inherit_only_from_product():
    """Специализированные продукты имеют ровно одного прямого родителя."""
    assert Smartphone.__bases__ == (Product,)
    assert LawnGrass.__bases__ == (Product,)


def test_abstract_contracts_and_mixin_are_in_actual_inheritance_chain():
    """Проверяется фактическая иерархия, а не только наличие имен классов."""
    assert inspect.isabstract(BaseProduct)
    assert inspect.isabstract(BaseProductContainer)
    assert Product.__bases__ == (CreationLogMixin, BaseProduct)
    assert Category.__bases__ == Order.__bases__ == (BaseProductContainer,)
    assert {"new_product", "price", "__str__", "__add__"} <= (
        BaseProduct.__abstractmethods__
    )
    assert "super" in calls_in(CreationLogMixin.__init__)
    assert "__repr__" in CreationLogMixin.__dict__
