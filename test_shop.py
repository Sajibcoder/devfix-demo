from shop import cart_total


def test_no_discount():
    assert cart_total([100, 200]) == 300


def test_percent_discount():
    assert cart_total([100, 100], 10) == 180
