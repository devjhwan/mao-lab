import pytest

from calc import divide


def test_divide_by_zero_message():
    with pytest.raises(ZeroDivisionError, match="cannot divide by zero"):
        divide(1, 0)
