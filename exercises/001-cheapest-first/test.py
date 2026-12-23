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


@pytest.mark.it("cheapest_first([{'name': 'Backpack', 'price': 38}, {'name': 'Pen', 'price': 1.2}, {'name': 'Notebook', 'price': 3.5}]) should return [{'name': 'Pen', 'price': 1.2}, {'name': 'Notebook', 'price': 3.5}, {'name': 'Backpack', 'price': 38}]")
def test_case_1():
    check("cheapest_first", ([{'name': 'Backpack', 'price': 38}, {'name': 'Pen', 'price': 1.2}, {'name': 'Notebook', 'price': 3.5}],), [{'name': 'Pen', 'price': 1.2}, {'name': 'Notebook', 'price': 3.5}, {'name': 'Backpack', 'price': 38}])


@pytest.mark.it("cheapest_first([{'name': 'A', 'price': 9}, {'name': 'B', 'price': 10}, {'name': 'C', 'price': 2}]) should return [{'name': 'C', 'price': 2}, {'name': 'A', 'price': 9}, {'name': 'B', 'price': 10}]")
def test_case_2():
    check("cheapest_first", ([{'name': 'A', 'price': 9}, {'name': 'B', 'price': 10}, {'name': 'C', 'price': 2}],), [{'name': 'C', 'price': 2}, {'name': 'A', 'price': 9}, {'name': 'B', 'price': 10}])


@pytest.mark.it("cheapest_first([{'name': 'Z', 'price': 5}, {'name': 'A', 'price': 5}]) should return [{'name': 'Z', 'price': 5}, {'name': 'A', 'price': 5}]")
def test_case_3():
    check("cheapest_first", ([{'name': 'Z', 'price': 5}, {'name': 'A', 'price': 5}],), [{'name': 'Z', 'price': 5}, {'name': 'A', 'price': 5}])


@pytest.mark.it("cheapest_first([{'name': 'A', 'price': 5}]) should return [{'name': 'A', 'price': 5}]")
def test_case_4():
    check("cheapest_first", ([{'name': 'A', 'price': 5}],), [{'name': 'A', 'price': 5}])


@pytest.mark.it("cheapest_first([]) should return []")
def test_case_5():
    check("cheapest_first", ([],), [])
