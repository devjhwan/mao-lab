from calc import median


def test_median_of_large_ints_is_exact():
    assert median([10**20 + 3, 10**20 + 1]) == 10**20 + 2
