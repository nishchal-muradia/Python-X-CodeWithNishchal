# Q12. Pair Counts
# Question
# Write a program that creates the given tuple of point tuples. Read a target point as two
# integers and print how many times that exact pair occurs.
# Sample input
# Query: 1 2. Points: ((1, 2), (2, 1), (1, 2), (3, 4))
# Sample output
# 2

points = ((1, 2), (2, 1), (1, 2), (3, 4))
target = tuple(map(int, input().split()))
print(points.count(target))


# Explanation
# Count exact tuple matches. A pair with the coordinates reversed is a different value.
