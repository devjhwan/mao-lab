import math

import pytest

from calc import clamp


@pytest.mark.parametrize(
    "value, low, high",
    [
        (1, 1.0, 10),
        (1.0, 1, 10),
        (0, 0.0, 5),
    ],
)
def test_clamp_value_equal_to_low_is_returned_unchanged(value, low, high):
    result = clamp(value, low, high)
    assert type(result) is type(value)
    assert result == value


def test_clamp_value_equal_to_low_keeps_sign_of_zero():
    result = clamp(0.0, -0.0, 1.0)
    assert math.copysign(1.0, result) == 1.0
