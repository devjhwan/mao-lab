from calc import average


def test_average_skips_none():
    assert average([1, None, 3]) == 2


def test_average_skips_none_at_edges():
    assert average([None, 4, 6, None]) == 5
