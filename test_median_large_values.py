from calc import median


def test_median_of_large_equal_values_does_not_overflow():
    assert median([1e308, 1e308]) == 1e308


def test_median_of_two_large_middle_values_does_not_overflow():
    assert median([1.7e308, 1e308]) == 1.35e308
