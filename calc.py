import math
import re
import statistics


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b


def power(a, b):
    return a ** b


def clamp(value, low, high):
    """Limit value to the inclusive range low..high."""
    if low > high:
        raise ValueError("low must not be greater than high")
    if value < low:
        return low
    if value > high:
        return high
    return value


def average(numbers):
    """Return the mean of numbers, ignoring None entries."""
    values = [n for n in numbers if n is not None]
    if not values:
        raise ValueError("cannot average an empty list")
    return statistics.mean(values)


def median(numbers):
    """Return the median of numbers, ignoring None entries.

    For an even count, returns the mean of the two middle values.
    """
    values = sorted(n for n in numbers if n is not None)
    if not values:
        raise ValueError("cannot take the median of an empty list")
    middle = len(values) // 2
    if len(values) % 2:
        return values[middle]
    # statistics.mean averages exactly, so large ints stay exact and large floats don't overflow.
    return statistics.mean(values[middle - 1 : middle + 1])


_TOKEN = re.compile(r"\s*(?:([0-9]+(?:\.[0-9]*)?|\.[0-9]+)|(.))", re.DOTALL)
_BINARY = {"+": (1, add), "-": (1, subtract), "*": (2, multiply), "/": (2, divide)}
_NEGATE = "neg"


def _apply(op, values):
    if op == _NEGATE:
        result = -values.pop()
    else:
        b = values.pop()
        a = values.pop()
        try:
            result = _BINARY[op][1](a, b)
        except ZeroDivisionError as exc:
            raise ValueError(str(exc)) from None
    if not math.isfinite(result):
        raise ValueError("result is out of range")
    values.append(result)


def evaluate(expression):
    """Safely evaluate an arithmetic expression with + - * /, parentheses and unary minus.

    Raises ValueError for any input that cannot be evaluated.
    """
    if not isinstance(expression, str):
        raise ValueError("expression must be a string")
    values = []
    ops = []
    expect_operand = True
    for match in _TOKEN.finditer(expression.rstrip()):
        number, symbol = match.groups()
        if expect_operand:
            if number is not None:
                value = float(number)
                if not math.isfinite(value):
                    raise ValueError("number is out of range")
                values.append(value)
                expect_operand = False
            elif symbol == "-":
                ops.append(_NEGATE)
            elif symbol == "(":
                ops.append("(")
            else:
                raise ValueError(f"unexpected {symbol!r}")
        elif symbol in _BINARY:
            precedence = _BINARY[symbol][0]
            while ops and ops[-1] != "(":
                top = ops[-1]
                if top != _NEGATE and _BINARY[top][0] < precedence:
                    break
                _apply(ops.pop(), values)
            ops.append(symbol)
            expect_operand = True
        elif symbol == ")":
            while ops and ops[-1] != "(":
                _apply(ops.pop(), values)
            if not ops:
                raise ValueError("unbalanced parentheses")
            ops.pop()
        else:
            raise ValueError(f"unexpected {(number or symbol)!r}")
    if expect_operand:
        raise ValueError("incomplete expression")
    while ops:
        op = ops.pop()
        if op == "(":
            raise ValueError("unbalanced parentheses")
        _apply(op, values)
    return values[0]
