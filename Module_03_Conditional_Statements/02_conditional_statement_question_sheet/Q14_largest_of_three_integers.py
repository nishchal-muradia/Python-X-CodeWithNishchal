# Q14. Largest of Three Integers
# Question
# Use if-else. Read three integers on one line. Print First is largest, Second is largest,
# or Third is largest. For a tie, choose the first largest value.
# Sample input
# 4 8 2
# Sample output
# Second is largest

try:
    first, second, third = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    if first >= second and first >= third:
        print("First is largest")
    else:
        if second >= third:
            print("Second is largest")
        else:
            print("Third is largest")


# Explanation
# Use the first integer that is at least as large as both others.
