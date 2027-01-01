# Q46. Ternary Maximum of Two
# Question
# Use a conditional expression. Read two integers on one line and print the larger value.
# Sample input
# 8 4
# Sample output
# 8

try:
    first, second = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    print(first if first >= second else second)


# Explanation
# Choose the first value when it is at least as high as the second.
