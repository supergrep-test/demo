import cart


def test_subtotal():
    items = [{"price": 10.0, "qty": 2}, {"price": 5.0, "qty": 1}]
    assert cart.subtotal(items) == 25.0


def test_apply_discount():
    assert cart.apply_discount(100.0, 10) == 90.0


def test_total_with_discount():
    items = [{"price": 20.0, "qty": 3}]
    assert cart.total(items, 25) == 45.0


def test_is_empty():
    assert cart.is_empty([]) is True
    assert cart.is_empty([{"price": 1.0, "qty": 1}]) is False
