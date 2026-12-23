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


@pytest.mark.it("find_number([10, 20, 30], 20) should return 1")
def test_case_1():
    check("find_number", ([10, 20, 30], 20), 1)


@pytest.mark.it("find_number([10, 20, 30], 10) should return 0")
def test_case_2():
    check("find_number", ([10, 20, 30], 10), 0)


@pytest.mark.it("find_number([10, 20, 30], 30) should return 2")
def test_case_3():
    check("find_number", ([10, 20, 30], 30), 2)


@pytest.mark.it("find_number([10, 20, 30], 25) should return -1")
def test_case_4():
    check("find_number", ([10, 20, 30], 25), -1)


@pytest.mark.it("find_number([10, 20, 30], 5) should return -1")
def test_case_5():
    check("find_number", ([10, 20, 30], 5), -1)


@pytest.mark.it("find_number([10, 20, 30], 99) should return -1")
def test_case_6():
    check("find_number", ([10, 20, 30], 99), -1)


@pytest.mark.it("find_number([10, 20, 20, 20, 30], 20) should return 1")
def test_case_7():
    check("find_number", ([10, 20, 20, 20, 30], 20), 1)


@pytest.mark.it("find_number([7], 7) should return 0")
def test_case_8():
    check("find_number", ([7], 7), 0)


@pytest.mark.it("find_number([], 7) should return -1")
def test_case_9():
    check("find_number", ([], 7), -1)


class CountedNumber(int):
    """A number that counts how many times it is compared with another one."""

    comparisons = 0

    def __eq__(self, other):
        CountedNumber.comparisons += 1
        return int(self) == int(other)

    def __lt__(self, other):
        CountedNumber.comparisons += 1
        return int(self) < int(other)

    def __gt__(self, other):
        CountedNumber.comparisons += 1
        return int(self) > int(other)

    __hash__ = int.__hash__


@pytest.mark.it("find_number should not look at all the numbers when there are 1,000")
def test_number_of_comparisons():
    numbers = [CountedNumber(number) for number in range(1000)]
    find_number = get_function("find_number")
    CountedNumber.comparisons = 0
    result = find_number(numbers, CountedNumber(998))
    comparisons = CountedNumber.comparisons
    assert result == 998, f"It should find 998 in position 998, but it returned {result!r}"
    assert comparisons <= 40, f"Your code compared {comparisons} numbers. With bisect_left, about 10 are enough"
