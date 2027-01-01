# Q18. Valid or Invalid Triangle
# Question
# Use if-else. Read three integer sides on one line. Print Valid triangle only if each
# pair adds up to more than the third.
# Sample input
# 1 2 3
# Sample output
# Invalid triangle

try:
    a, b, c = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    if a + b > c and a + c > b and b + c > a:
        print("Valid triangle")
    else:
        print("Invalid triangle")


# Explanation
# All three triangle inequalities must hold.
