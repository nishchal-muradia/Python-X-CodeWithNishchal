# Q2. Boxes for an Order
# Question
# Write a program that reads a nonnegative item count and positive box capacity. Use
# math.ceil() to find how many boxes are needed. Print 0 when there are no items.
# Sample input
# 25 6
# Sample output
# 5

import math

items, capacity = map(int, input().split())
print(math.ceil(items / capacity))


# Explanation
# Round the quotient up so any leftover items get a box.
