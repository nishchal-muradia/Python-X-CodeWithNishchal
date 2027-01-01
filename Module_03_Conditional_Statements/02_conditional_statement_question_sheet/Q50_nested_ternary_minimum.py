# Q50. Nested Ternary Minimum
# Question
# Use a conditional expression. Read three integers and find the smallest using nested
# conditional expressions.
# Sample input
# 9 2 7
# Sample output
# 2

try:
    a, b, c = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    smallest = (a if a <= c else c) if a <= b else (b if b <= c else c)
    print(smallest)


# Explanation
# Choose the smaller value from the pair that could contain the overall minimum.
