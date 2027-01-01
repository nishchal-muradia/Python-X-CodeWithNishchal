# Q49. Ternary Pass or Fail
# Question
# Use a conditional expression. Read marks. Print Pass from 40 and Fail below 40.
# Sample input
# 39
# Sample output
# Fail

try:
    marks = int(input())
except ValueError:
    print("Invalid input")
else:
    if marks < 0 or marks > 100:
        print("Invalid input")
    else:
        print("Pass" if marks >= 40 else "Fail")


# Explanation
# The conditional expression includes the passing cutoff of 40.
