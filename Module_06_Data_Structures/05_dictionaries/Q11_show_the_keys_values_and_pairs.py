# Q11. Show the Keys, Values and Pairs
# Question
# Write a program that creates the dictionary in the given order. Use keys(), values() and
# items() to print three lists in that order.
# Sample input
# Price dictionary: {'pen': 10, 'book': 45}
# Sample output
# ['pen', 'book']
# [10, 45]
# [('pen', 10), ('book', 45)]

prices = {"pen": 10, "book": 45}
print(list(prices.keys()))
print(list(prices.values()))
print(list(prices.items()))


# Explanation
# Convert each dictionary view to a list to display its contents in insertion order.
