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


class CountedId(str):
    """An ID that counts how many times it is compared with another one."""

    comparisons = 0

    def __eq__(self, other):
        CountedId.comparisons += 1
        return str.__eq__(self, other)

    __hash__ = str.__hash__


CUSTOMERS = [{"id": "C1", "name": "Ana"}, {"id": "C2", "name": "Luis"}, {"id": "C3", "name": "Eva"}]


def as_rows(result):
    assert result is not None, "add_customer_names returned None. Did you forget the return statement?"
    return [tuple(row) for row in result]


@pytest.mark.it("The program should print the same result as before")
def test_same_output(capsys):
    load_app()
    lines = [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]
    expected = ["(101, 'Ana')", "(102, 'Luis')", "(103, 'Ana')", "(104, 'Unknown')"]
    assert lines == expected, f"Expected {expected}, but the program printed {lines}"


@pytest.mark.it("add_customer_names should keep the order and use 'Unknown' for missing customers")
def test_other_orders():
    orders = [{"number": 9, "customer_id": "C3"}, {"number": 2, "customer_id": "X"}, {"number": 5, "customer_id": "C3"}]
    result = as_rows(get_function("add_customer_names")(orders, CUSTOMERS))
    assert result == [(9, "Eva"), (2, "Unknown"), (5, "Eva")], f"It returned {result}"


@pytest.mark.it("add_customer_names should work without orders or without customers")
def test_empty_lists():
    add_customer_names = get_function("add_customer_names")
    assert as_rows(add_customer_names([], CUSTOMERS)) == []
    assert as_rows(add_customer_names([{"number": 1, "customer_id": "C1"}], [])) == [(1, "Unknown")]


@pytest.mark.it("It should not go through all the customers for each order")
def test_number_of_comparisons():
    size = 200
    customers = [{"id": CountedId(f"C{n}"), "name": f"Name {n}"} for n in range(size)]
    orders = [{"number": n, "customer_id": CountedId(f"C{size - 1 - n}")} for n in range(size)]
    add_customer_names = get_function("add_customer_names")
    CountedId.comparisons = 0
    result = as_rows(add_customer_names(orders, customers))
    comparisons = CountedId.comparisons
    assert result == [(n, f"Name {size - 1 - n}") for n in range(size)], "The names are not correct with 200 orders"
    assert comparisons <= size * 5, (
        f"With 200 orders and 200 customers, your code compared {comparisons} IDs. Create a dictionary before the loop"
    )
