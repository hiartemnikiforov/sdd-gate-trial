def apply(price, percent):
    if percent > 20:
        raise ValueError("Discount is too high")
    return price * (100 - percent) / 100

# Trial comment
