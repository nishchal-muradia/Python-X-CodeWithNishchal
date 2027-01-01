# Q8. Update a Coordinate
# Question
# Write a program that starts with the tuple (3, 5) and reads a new second coordinate.
# Create a new tuple with the updated coordinate. Print both tuples on separate lines.
# Sample input
# 8
# Sample output
# (3, 5)
# (3, 8)

original = (3, 5)
new_y = int(input())
updated = (original[0], new_y)
print(original)
print(updated)


# Explanation
# Tuples cannot be edited in place. Build a new one using the original first coordinate.
