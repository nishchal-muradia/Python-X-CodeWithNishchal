# Q2. Count Down with Recursion
# Question
# Write a program that reads an integer from 0 through 20 and calls a recursive function
# that prints one number per line from the input down to 0. Stop making calls once 0 has
# been printed.
# Sample input
# 3
# Sample output
# 3
# 2
# 1
# 0

def count_down(number):
    print(number)
    if number > 0:
        count_down(number - 1)


count_down(int(input()))


# Explanation
# Print first, then call the function for the next lower number only if the current number
# is positive.
