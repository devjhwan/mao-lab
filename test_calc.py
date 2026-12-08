import pytest

from calc import add, average, clamp, divide, evaluate, median, multiply, power, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 0.5) == -1


def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
    assert power(2, -1) == 0.5


def test_average():
    assert average([1, 2, 3]) == 2
    assert average([2.5]) == 2.5


def test_average_empty():
    with pytest.raises(ValueError):
        average([])


@pytest.mark.parametrize(
    "numbers, expected",
    [
        ([3, 1, 2], 2),
        ([5], 5),
        ([4, 1, 3, 2], 2.5),
        ([1, None, 3], 2),
        ([None, 7, None, -1.5], 2.75),
    ],
)
def test_median(numbers, expected):
    assert median(numbers) == expected


def test_median_does_not_modify_input():
    numbers = [3, None, 1, 2]
    median(numbers)
    assert numbers == [3, None, 1, 2]


@pytest.mark.parametrize("numbers", [[], [None, None]])
def test_median_empty(numbers):
    with pytest.raises(ValueError):
        median(numbers)


@pytest.mark.parametrize(
    "value, low, high, expected",
    [
        (5, 1, 10, 5),
        (-3, 1, 10, 1),
        (99, 1, 10, 10),
        (1, 1, 10, 1),
        (10, 1, 10, 10),
        (0, 4, 4, 4),
        (4, 4, 4, 4),
        (9, 4, 4, 4),
        (2.5, -1.5, 1.5, 1.5),
    ],
)
def test_clamp(value, low, high, expected):
    assert clamp(value, low, high) == expected


@pytest.mark.parametrize("value", [-100, 3, 5, 100])
def test_clamp_low_greater_than_high(value):
    with pytest.raises(ValueError):
        clamp(value, 5, 3)


def test_divide():
    assert divide(6, 3) == 2
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("1 + 2 * 3", 7),
        ("(1 + 2) * 3", 9),
        ("-2 * -0.5", 1),
        ("10 - 4 - 3", 3),
        ("8 / 4 / 2", 1),
        ("-(2 + 3) * .5", -2.5),
        ("2 - -3", 5),
        (" 42 ", 42),
        ("(" * 100000 + "1" + ")" * 100000, 1),
    ],
)
def test_evaluate(expression, expected):
    assert evaluate(expression) == expected


@pytest.mark.parametrize(
    "expression",
    [
        "",
        "   ",
        "1 +",
        "* 2",
        "1 2",
        "(1 + 2",
        "1 + 2)",
        "()",
        "1 / 0",
        "1 / (2 - 2)",
        "2 ** 3",
        "1e5",
        "inf",
        "nan",
        "1_000",
        "1..2",
        "+1",
        "__import__('os').system('echo hacked')",
        "\x00",
        "١",
        "9" * 400,
        "1" + "0" * 300 + " * 1" + "0" * 300,
        "(" * 100000 + "1",
    ],
)
def test_evaluate_invalid(expression):
    with pytest.raises(ValueError):
        evaluate(expression)


def test_evaluate_rejects_non_string():
    with pytest.raises(ValueError):
        evaluate(None)
