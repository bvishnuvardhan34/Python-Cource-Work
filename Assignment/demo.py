# Real-World Example: flipcart
# Task 1: Taking inputs from the user

# 1. User pincode (int)
user_pincode = int(input("Enter your delivery pincode: "))

# 2. Customer name (string)
customer_name = input("Enter customer name: ")

# 3. Total order value (float)
order_total = float(input("Enter total order value: "))

# 4. Product categories searched (list)
searched_categories = input("Enter searched categories (space-separated): ").split( )

# 5. Delivery address details (tuple)
delivery_address = tuple(input("Enter address (City, State, Country): ").split(','))

# 6. Applied coupons (set)
applied_coupons = set(input("Enter applied coupons (comma-separated): ").split(','))

# 7. Cart items with details (dictionary)
# Sample: {"Laptop": {"Brand": "HP", "Price": 55000, "Qty": 1}}
cart_items = eval(input("Enter cart items with details (dictionary format): "))

# 8. Plus Member status (bool)
is_plus_member = bool(int(input("Are you a Plus Member? (1 for Yes, 0 for No): ")))


# Sample Input Values:
# Enter your delivery pincode: 000501
# Enter customer name: vishnu vardhan
# Enter total order value: 1499.50
# Enter searched categories (space-separated): Electronice Lowprice Branded
# Enter applied coupons (comma-separated): VI341,SE22,JI122
# Enter cart items with details (dictionary format): {"Laptop": {"Brand": "HP", "Price": 55000, "Qty": 1}}
# Are you a Plus Member? (1 for Yes, 0 for No): 1


# Task 2: Display details using different formatting methods

# 1. Comma-separated output
print("Customer Name:", customer_name, "Pincode:", user_pincode, "Plus Member:", is_plus_member, sep=', ')
# Output: Customer Name: vishnu-vardhan, Pincode: 000501, Plus Member: True

# 2. Percentage formatting (using % operator)
print("Total Order Amount: ₹%.2f" % order_total)
# Output: Total Order Amount: ₹1499.50

# 3. Using f-strings (formatted string literals)
print(f"Searched Categories: {searched_categories}")
print(f"Shipping Location: {delivery_address}")
print(f"Active Coupons: {applied_coupons}")

# 4. Using str.format() method
print("Items in Cart: {}".format(cart_items))
# Output:
# Items in Cart: 
# {'iPhone 15': {'Price': 79900, 'Qty': 1},
# 'Case': {'Price': 999, 'Qty': 2}}

