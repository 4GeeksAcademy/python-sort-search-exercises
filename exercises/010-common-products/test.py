import copy
import importlib.util
import os
import sys

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    spec.loader.exec_module(module)
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


def same(result, expected):
    """Compare two values. Decimal numbers can have a very small difference."""
    if isinstance(expected, float) and isinstance(result, (int, float)):
        return result == pytest.approx(expected)
    if type(result) is not type(expected) and not (isinstance(result, (int, float)) and isinstance(expected, (int, float))):
        return False
    if isinstance(expected, (list, tuple)):
        return len(result) == len(expected) and all(same(a, b) for a, b in zip(result, expected))
    if isinstance(expected, dict):
        return result.keys() == expected.keys() and all(same(result[key], expected[key]) for key in expected)
    return result == expected


def check(name, arguments, expected):
    """Call a function and compare what it returns. The arguments must not change."""
    received = copy.deepcopy(arguments)
    result = get_function(name)(*received)
    call = f"{name}({', '.join(repr(argument) for argument in arguments)})"
    assert result is not None or expected is None, f"{call} returned None. Did you forget the return statement?"
    assert same(result, expected), f"{call} should return {expected!r}, but it returned {result!r}"
    assert received == arguments, f"{call} should not change the values it receives"


@pytest.mark.it("common_products(['rice', 'bread', 'milk'], ['milk', 'eggs', 'rice']) should return ['rice', 'milk']")
def test_case_1():
    check("common_products", (['rice', 'bread', 'milk'], ['milk', 'eggs', 'rice']), ['rice', 'milk'])


@pytest.mark.it("common_products(['d', 'c', 'b', 'a'], ['a', 'b', 'c', 'd']) should return ['d', 'c', 'b', 'a']")
def test_case_2():
    check("common_products", (['d', 'c', 'b', 'a'], ['a', 'b', 'c', 'd']), ['d', 'c', 'b', 'a'])


@pytest.mark.it("common_products(['rice'], ['milk']) should return []")
def test_case_3():
    check("common_products", (['rice'], ['milk']), [])


@pytest.mark.it("common_products(['rice'], ['rice']) should return ['rice']")
def test_case_4():
    check("common_products", (['rice'], ['rice']), ['rice'])


@pytest.mark.it("common_products([], ['milk']) should return []")
def test_case_5():
    check("common_products", ([], ['milk']), [])


@pytest.mark.it("common_products(['milk'], []) should return []")
def test_case_6():
    check("common_products", (['milk'], []), [])


class CountedProduct(str):
    """A product that counts how many times it is used in a comparison or placed in a set or dictionary."""

    operations = 0

    def __eq__(self, other):
        CountedProduct.operations += 1
        return str.__eq__(self, other)

    def __hash__(self):
        CountedProduct.operations += 1
        return str.__hash__(self)


@pytest.mark.it("It should not go through the whole second list for each product")
def test_number_of_operations():
    size = 200
    first = [CountedProduct(f"product {number}") for number in range(size)]
    second = [CountedProduct(f"product {number}") for number in range(size * 2 - 1, size // 2 - 1, -1)]
    common_products = get_function("common_products")
    CountedProduct.operations = 0
    result = common_products(first, second)
    operations = CountedProduct.operations
    assert result == [f"product {number}" for number in range(size // 2, size)], "The result is not correct with 200 products"
    assert operations <= size * 12, (
        f"With 200 products in the first store, your code needed {operations} operations. Create a set before the loop"
    )
