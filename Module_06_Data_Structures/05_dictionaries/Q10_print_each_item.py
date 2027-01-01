# Q10. Print Each Item
# Question
# Make the given dictionary in the order shown. Use a for loop with items() to print one
# product and price per line, in the same order.
# Sample input
# Fixed prices: {'pen': 10, 'book': 50, 'eraser': 5}
# Sample output
# pen 10
# book 50
# eraser 5

prices = {"pen": 10, "book": 50, "eraser": 5}
for product, price in prices.items():
    print(product, price)


# Explanation
# items() supplies one key and value together in insertion order.
