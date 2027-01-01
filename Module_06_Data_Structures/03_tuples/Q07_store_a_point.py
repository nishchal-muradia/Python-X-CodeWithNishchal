# Q7. Store a Point
# Question
# Write a program that reads two integers, packs them into a tuple and prints the tuple.
# Then unpack the same tuple and print the coordinates on a labeled line.
# Sample input
# 4 -2
# Sample output
# (4, -2)
# x=4, y=-2

first, second = map(int, input().split())
point = (first, second)
print(point)
x, y = point
print(f"x={x}, y={y}")


# Explanation
# Pack two values into the tuple, then unpack them into two coordinate variables.
