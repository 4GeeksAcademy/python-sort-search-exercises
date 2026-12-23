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


@pytest.mark.it("ranking([('Tom', 70), ('Eva', 90), ('Ana', 70)]) should return [('Eva', 90), ('Ana', 70), ('Tom', 70)]")
def test_case_1():
    check("ranking", ([('Tom', 70), ('Eva', 90), ('Ana', 70)],), [('Eva', 90), ('Ana', 70), ('Tom', 70)])


@pytest.mark.it("ranking([('C', 5), ('B', 5), ('A', 5)]) should return [('A', 5), ('B', 5), ('C', 5)]")
def test_case_2():
    check("ranking", ([('C', 5), ('B', 5), ('A', 5)],), [('A', 5), ('B', 5), ('C', 5)])


@pytest.mark.it("ranking([('Ana', 9), ('Tom', 100)]) should return [('Tom', 100), ('Ana', 9)]")
def test_case_3():
    check("ranking", ([('Ana', 9), ('Tom', 100)],), [('Tom', 100), ('Ana', 9)])


@pytest.mark.it("ranking([('Ana', 0)]) should return [('Ana', 0)]")
def test_case_4():
    check("ranking", ([('Ana', 0)],), [('Ana', 0)])


@pytest.mark.it("ranking([]) should return []")
def test_case_5():
    check("ranking", ([],), [])
