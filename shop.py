def cart_total(prices, discount_percent=0):
    total = sum(prices)
    return total - (total * discount_percent / 100)
