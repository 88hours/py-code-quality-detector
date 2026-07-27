"""Tests for the calculator module."""

import pytest

from sample.calculator import (
    DivisionByZeroError,
    add,
    divide,
    multiply,
    power,
    subtract,
)


def test_add() -> None:
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract() -> None:
    assert subtract(10, 4) == 6
    assert subtract(0, 5) == -5


def test_multiply() -> None:
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10
    assert multiply(0, 99) == 0


def test_divide() -> None:
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_divide_by_zero() -> None:
    with pytest.raises(DivisionByZeroError):
        divide(5, 0)


def test_power() -> None:
    assert power(2, 10) == 1024
    assert power(3, 0) == 1
    assert power(5, 1) == 5
