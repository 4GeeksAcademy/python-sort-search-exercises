import importlib.util
import os

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


def expected_result(numbers, target):
    low, high, comparisons = 0, len(numbers) - 1, 0
    while low <= high:
        middle = (low + high) // 2
        comparisons += 1
        if numbers[middle] == target:
            return middle, comparisons
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1, comparisons


def check(numbers, target, name=None):
    call = f"binary_search({name or numbers}, {target})"
    result = get_function("binary_search")(numbers, target)
    assert isinstance(result, (tuple, list)) and len(result) == 2, f"{call} should return two values, but it returned {result!r}"
    position, comparisons = expected_result(numbers, target)
    assert result[0] == position, f"{call} should find position {position}, but it returned {result[0]}"
    assert result[1] == comparisons, f"{call} should need {comparisons} comparison(s), but you counted {result[1]}"


@pytest.mark.it("It should find 7 in [1, 3, 5, 7, 9] with 2 comparisons")
def test_example():
    check([1, 3, 5, 7, 9], 7)


@pytest.mark.it("It should find the first and the last number")
def test_first_and_last():
    check([2, 4, 6, 8, 10, 12], 2)
    check([2, 4, 6, 8, 10, 12], 12)


@pytest.mark.it("It should return -1 when the number is not in the list")
def test_missing():
    for target in (0, 5, 99):
        check([2, 4, 6, 8, 10, 12], target)


@pytest.mark.it("It should work with an empty list and with only one number")
def test_small_lists():
    check([], 4)
    check([4], 4)
    check([4], 5)


@pytest.mark.it("It should need 10 comparisons or fewer with 1,000 numbers")
def test_big_list():
    numbers = list(range(0, 2000, 2))
    for target in (0, 998, 1998, 777):
        check(numbers, target, name="1,000 numbers")
