# Q1. Make a Set
# Question
# Create a set from the given list. Print the number of items in the set, then print its
# items as a sorted list so the output order is predictable.
# Sample input
# Fixed list: [3, 1, 3, 2]
# Sample output
# 3
# [1, 2, 3]

numbers = [3, 1, 3, 2]
unique = set(numbers)
print(len(unique))
print(sorted(unique))


# Explanation
# A set stores each distinct value once. sorted() puts it into a predictable order.
