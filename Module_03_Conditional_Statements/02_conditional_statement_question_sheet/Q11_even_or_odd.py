# Q11. Even or Odd
# Question
# Use if-else. Read one integer and print Even or Odd.
# Sample input
# 7
# Sample output
# Odd

try:
    number = int(input())
except ValueError:
    print("Invalid input")
else:
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")


# Explanation
# A remainder of zero when divided by 2 means even.
