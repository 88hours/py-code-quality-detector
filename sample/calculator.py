"""Simple calculator module."""


class DivisionByZeroError(Exception):
    """Raised when dividing by zero."""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of a and b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of a divided by b."""
    if b == 0:
        raise DivisionByZeroError("Cannot divide by zero.")
    return a / b


def power(base: float, exp: int) -> float:
    """Return base raised to the power of exp."""
    return base**exp
