
def calculate_total(price, quantity):
    # Validate unit price
    if price <= 0:
        raise ValueError("Price must be greater than zero.")

    # Validate quantity
    if quantity < 0:
        raise ValueError("Quantity cannot be negative.")

    # Calculate total cost
    total = price * quantity

    # Assertion: total must not be negative
    assert total >= 0, "Total must not be negative"

    return total


def main():
    try:
        # Get product name
        name = input("Product name: ").strip()

        if not name:
            raise ValueError("Product name cannot be empty.")

        # Get price and quantity
        price = float(input("Unit price: "))
        quantity = int(input("Quantity: "))

        # Calculate total
        total = calculate_total(price, quantity)

        # Display receipt
        print("\n========== PRODUCT RECEIPT ==========")
        print(f"Product: {name}")
        print(f"Unit price: {price:.2f}")
        print(f"Quantity: {quantity}")
        print("-------------------------------------")
        print(f"Total cost: {total:.2f}")
        print("Thank you for your purchase!")
        print("=====================================")

    except ValueError as error:
        print(f"Invalid order: {error}")


if __name__ == "__main__":
    main()
