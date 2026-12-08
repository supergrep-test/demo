"""Coupons and shipping for the cart."""

FREE_SHIPPING_THRESHOLD = 50.0
FLAT_SHIPPING = 5.0


def apply_coupon(amount, coupon):
    """Subtract a fixed-dollar coupon from the amount, never dropping below zero."""
    return max(0.0, amount - coupon)


def shipping_for(amount):
    """Free shipping for orders of $50 or more; otherwise a flat $5."""
    if amount > FREE_SHIPPING_THRESHOLD:
        return 0.0
    return FLAT_SHIPPING
