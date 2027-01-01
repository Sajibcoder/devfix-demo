def cart_total(prices, discount_percent=0):
    """Calculate the total price of items after applying a discount.

    The ``discount_percent`` argument can be provided either as a percentage
    (e.g. ``10`` for *10 %*) or as a fractional value (e.g. ``0.1`` for *10 %*).
    The function normalises the value so that both forms produce the same
    result.
    """
    total = sum(prices)
    # If the discount is given as a fraction (less than 1), treat it as a
    # proportion rather than a percentage.
    if discount_percent < 1:
        discount = total * discount_percent
    else:
        discount = total * discount_percent / 100
    return total - discount
