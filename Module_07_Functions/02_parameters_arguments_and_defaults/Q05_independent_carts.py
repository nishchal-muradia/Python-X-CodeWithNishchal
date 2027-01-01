# Q5. Independent Carts
# Question
# Define add_item(item, cart=None) to append and return the cart. Create a list only for
# None. Put tea and rice in separate carts, add sugar to the first, and print both.
# Sample input
# Calls: add tea, add rice, add sugar to the first cart
# Sample output
# ['tea', 'sugar']
# ['rice']

def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart


first = add_item("tea")
second = add_item("rice")
add_item("sugar", first)
print(first)
print(second)


# Explanation
# Create a fresh list when no cart is given. Passing an existing cart appends to that
# list.
