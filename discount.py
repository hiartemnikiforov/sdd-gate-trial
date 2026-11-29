def apply(price, percent):
    if percent > 30:
        raise ValueError("Discount is too high")
    return price * (100 - percent) / 100
