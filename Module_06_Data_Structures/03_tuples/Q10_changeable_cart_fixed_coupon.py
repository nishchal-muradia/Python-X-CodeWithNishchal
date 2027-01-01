# Q10. Changeable Cart, Fixed Coupon
# Question
# Write a program that stores the given items in a list and the given coupon rules in a
# tuple. Append one item to the cart and unpack the coupon into a name and percentage
# before printing.
# Sample input
# Cart: ['pen']. Additional item: book. Coupon: ('WELCOME', 10)
# Sample output
# ['pen', 'book']
# WELCOME 10

cart = ["pen"]
coupon = ("WELCOME", 10)
cart.append("book")
name, discount = coupon
print(cart)
print(name, discount)


# Explanation
# Append to the list and unpack the two fixed coupon values into separate names.
