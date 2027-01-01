# Q13. Compare Two Integers
# Question
# Use if-else. Read two integers on one line and print First is greater, Second is
# greater, or Both are equal.
# Sample input
# 7 7
# Sample output
# Both are equal

try:
    first, second = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    if first == second:
        print("Both are equal")
    else:
        if first > second:
            print("First is greater")
        else:
            print("Second is greater")


# Explanation
# Check equality first, then decide which of the unequal values is greater.
