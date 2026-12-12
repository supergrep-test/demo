"""A tiny shopping cart: subtotal and an optional percentage discount."""


def subtotal(items):
    """Sum of price * qty over items (each a dict with 'price' and 'qty')."""
    return sum(item["price"] * item["qty"] for item in items)


def apply_discount(amount, percent):
    """Apply a percentage discount (0-100) to an amount."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return amount * (1 - percent / 100)


def total(items, percent=0):
    """Cart total after an optional percentage discount."""
    return apply_discount(subtotal(items), percent)


def heaviest_item(items):
    """Return the item with the highest price * qty line total."""
    return max(items, key=lambda item: item["price"] * item["qty"])
