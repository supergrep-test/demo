import coupons


def test_apply_coupon():
    assert coupons.apply_coupon(30.0, 5.0) == 25.0


def test_apply_coupon_never_drops_below_zero():
    assert coupons.apply_coupon(3.0, 5.0) == 0.0


def test_shipping_charged_below_threshold():
    assert coupons.shipping_for(20.0) == 5.0


def test_shipping_free_above_threshold():
    assert coupons.shipping_for(60.0) == 0.0


def test_shipping_charged_at_threshold():
    assert coupons.shipping_for(50.0) == 5.0
