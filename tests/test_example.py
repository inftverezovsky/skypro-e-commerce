"""Запуск точного учебного примера и проверка локального main.py."""

import ast
import hashlib
import runpy
from pathlib import Path

from src.category import Category
from src.lawn_grass import LawnGrass
from src.product import Product
from src.smartphone import Smartphone

EXAMPLE = Path(__file__).parent / "examples" / "15.1_main.py.txt"
EXAMPLE_SHA256 = (
    "a3583c54d4c389386dd307d363daaf42445452f4b9936b2c2dd22566055adf1e"
)


def test_exact_course_example(capsys):
    """Оригинал выполняется без изменений с предоставленными классами."""
    assert hashlib.sha256(EXAMPLE.read_bytes()).hexdigest() == EXAMPLE_SHA256
    namespace = runpy.run_path(
        str(EXAMPLE),
        init_globals={"Product": Product, "Category": Category},
        run_name="__main__",
    )

    assert namespace["category1"].name == "Смартфоны"
    assert Category.category_count == 1
    assert Category.product_count == 3
    assert str(namespace["category1"]) == (
        "Смартфоны, количество продуктов: 27 шт."
    )
    assert capsys.readouterr().out.splitlines()[-3:] == [
        "2580000.0", "1334000.0", "2114000.0"
    ]


def test_previous_course_example(capsys):
    """Пример 14.2 продолжает работать после добавления магических методов."""
    previous = Path(__file__).parent / "examples" / "14.2_main.py.txt"
    expected_hash = (
        "c57c24aca79980628473d6c793d648b1c3c962d770c7e4cee16154be7d128381"
    )
    assert hashlib.sha256(previous.read_bytes()).hexdigest() == expected_hash
    namespace = runpy.run_path(
        str(previous),
        init_globals={"Product": Product, "Category": Category},
        run_name="__main__",
    )

    assert namespace["new_product"].price == 800
    assert Category.product_count == 4
    assert Category.category_count == 1
    output = capsys.readouterr().out
    assert output.count("Цена не должна быть нулевая или отрицательная") == 2


def test_main_keeps_example_behavior():
    """Форматирование и импорты не меняют исполняемый код примера."""
    main_path = Path(__file__).parents[1] / "main.py"
    main_tree = ast.parse(main_path.read_text(encoding="utf-8"))
    current = EXAMPLE.with_name("17.1_main.py.txt")
    example_tree = ast.parse(current.read_text(encoding="utf-8"))

    assert ast.dump(main_tree.body[-1]) == ast.dump(example_tree.body[0])


def test_exact_inheritance_example(capsys):
    """Исходный 16.1 выполняется дословно и получает ожидаемые результаты."""
    example = EXAMPLE.with_name("16.1_main.py.txt")
    assert hashlib.sha256(example.read_bytes()).hexdigest() == (
        "6ccf76e0420d1bbdf64d1e80544695be3fa2b7c46dc540eb576e3f0625e0aa50"
    )
    namespace = runpy.run_path(
        str(example),
        init_globals={"Smartphone": Smartphone, "LawnGrass": LawnGrass,
                      "Category": Category},
        run_name="__main__",
    )

    assert namespace["smartphone_sum"] == 2580000.0
    assert namespace["grass_sum"] == 16750.0
    assert Category.product_count == 5
    assert Category.category_count == 2
    output = capsys.readouterr().out
    assert "Возникла ошибка TypeError при попытке сложения" in output
    assert "Возникла ошибка TypeError при добавлении не продукта" in output
    assert "Не возникла" not in output


def test_exact_abstract_products_example(capsys):
    """Оригинал 16.2 выполняется без изменений и печатает создание товаров."""
    example = EXAMPLE.with_name("16.2_main.py.txt")
    assert hashlib.sha256(example.read_bytes()).hexdigest() == (
        "e099f4f2ac1c7e4fd48557fb42aac1ced84117c75ee0e40b2ef2ba7ec425ec14"
    )
    namespace = runpy.run_path(
        str(example), init_globals={"Product": Product, "Category": Category},
        run_name="__main__",
    )
    assert namespace["product4"].quantity == 7
    assert Category.category_count == 2
    assert Category.product_count == 4
    output = capsys.readouterr().out.splitlines()
    assert len([line for line in output if line.startswith("Product(")]) == 4
    assert output[-2:] == ["2", "4"]


def test_exact_exceptions_example(capsys):
    """Оригинал 17.1 получает ValueError и обе ожидаемые средние цены."""
    example = EXAMPLE.with_name("17.1_main.py.txt")
    assert hashlib.sha256(example.read_bytes()).hexdigest() == (
        "3df8cb3e78543fa2afa498f1c981db1a4940d13d38fd17b67d35321858a4fce9"
    )
    namespace = runpy.run_path(
        str(example), init_globals={"Product": Product, "Category": Category},
        run_name="__main__",
    )
    assert "product_invalid" not in namespace
    assert namespace["category1"].middle_price() == (
        180000 + 210000 + 31000
    ) / 3
    assert namespace["category_empty"].middle_price() == 0
    assert Category.product_count == 3
    assert Category.category_count == 2
    output = capsys.readouterr().out
    assert "Возникла ошибка ValueError" in output
    assert "Не возникла" not in output
    assert output.splitlines()[-2:] == ["140333.33333333334", "0"]
