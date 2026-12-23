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


COSTS = ["o(1)", "o(logn)", "o(n)", "o(nlogn)", "o(n²)"]


def read_cost():
    cost = getattr(load_app(), "cost", None)
    assert isinstance(cost, str) and cost.strip(), "Write one of the five texts in the variable cost"
    return cost.lower().replace(" ", "").replace("^2", "²").replace("**2", "²")


@pytest.mark.it("cost should be one of the five texts of the table")
def test_valid_cost():
    assert read_cost() in COSTS, "Copy one of the texts of the table, such as \"O(n)\""


@pytest.mark.it("cost should be the cost of has_repeated_names")
def test_cost():
    cost = read_cost()
    hint = "Look at the lines the program prints: when there are 10 times more names, how many times more comparisons are there?"
    assert cost == COSTS[-1], hint


@pytest.mark.it("has_repeated_names should be the same as before")
def test_function_is_the_same():
    function = getattr(load_app(), "has_repeated_names", None)
    assert callable(function), "Don't delete has_repeated_names"
    assert function(["a", "b", "c", "d"]) == (False, 6) and function(["a", "b", "a"]) == (True, 2), "Don't change has_repeated_names"
