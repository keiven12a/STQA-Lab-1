
def calculate_discounted_price(price, discount_rate):
    if price < 0:
        raise ValueError("Price cannot be negative.")

    if not 0 <= discount_rate <= 1:
        raise ValueError("Discount rate must be between 0 and 1.")

    return price * (1 - discount_rate)


print(calculate_discounted_price(100, 0.20))
