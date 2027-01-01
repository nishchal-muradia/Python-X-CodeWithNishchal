# Q51. Nested Ternary Maximum
# Question
# Use a conditional expression. Read three integers and find the largest using nested
# conditional expressions.
# Sample input
# 9 2 7
# Sample output
# 9

try:
    a, b, c = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    largest = (a if a >= c else c) if a >= b else (b if b >= c else c)
    print(largest)


# Explanation
# Choose the larger value from the pair that could contain the overall maximum.
