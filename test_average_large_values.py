from calc import average


def test_average_of_large_equal_values_does_not_overflow():
    assert average([1e308, 1e308]) == 1e308
