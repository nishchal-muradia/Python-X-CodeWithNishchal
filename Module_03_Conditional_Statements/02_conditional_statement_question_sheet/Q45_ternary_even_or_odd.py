# Q45. Ternary Even or Odd
# Question
# Use a conditional expression. Read an integer and choose Even or Odd.
# Sample input
# 6
# Sample output
# Even

try:
    number = int(input())
except ValueError:
    print("Invalid input")
else:
    print("Even" if number % 2 == 0 else "Odd")


# Explanation
# The conditional expression selects Even when the remainder is zero.
