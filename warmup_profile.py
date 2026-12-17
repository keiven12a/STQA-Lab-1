
# Warm-up Profile: Product Receipt

# Get input from the user
product_name = input("Enter product name: ")
unit_price = float(input("Enter unit price: "))
quantity = int(input("Enter quantity: "))

# Calculate total price
total = unit_price * quantity

# Print a friendly receipt
print("\n========== PRODUCT RECEIPT ==========")
print("Thank you for your purchase!")
print("Product Name:", product_name)
print("Unit Price:  $", unit_price)
print("Quantity:    ", quantity)
print("-------------------------------------")
print("Total Price: $", total)
print("Have a nice day!")
print("=====================================")
