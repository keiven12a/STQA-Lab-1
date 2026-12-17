
def read_quantity():
    try:
        quantity = int(input("Enter quantity: "))

        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        return quantity

    except ValueError as error:
        print(f"Invalid quantity: {error}")
        return None


quantity = read_quantity()

if quantity is not None:
    print(f"Accepted quantity: {quantity}")
