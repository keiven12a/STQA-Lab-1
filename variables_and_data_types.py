
# Variables and data types
product = input("Enter product name: ")  # str: text
price = float(input("Enter product price: "))  # float: decimal number
quantity = int(input("Enter quantity: "))  # int: whole number
in_stock = True  # bool: True or False

# Input is read as text, so convert it when needed
name = input("Your name: ")
print("Welcome,", name)

# A condition chooses what to do
if quantity > 0:
    print("Quantity is positive")
else:
    print("No items ordered")

# A function packages reusable behavior
def calculate_total(unit_price, count):
    return unit_price * count

print("Product:", product)
print("Price:", price)
print("Quantity:", quantity)
print("Total price:", calculate_total(price, quantity))
