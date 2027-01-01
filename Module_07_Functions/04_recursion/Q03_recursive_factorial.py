# Q3. Recursive Factorial
# Question
# Write a recursive function that returns 1 for input 0 and otherwise returns n times the
# factorial of n minus 1. Read an integer from 0 through 12 and print the returned value.
# Sample input
# 5
# Sample output
# 120

def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)


print(factorial(int(input())))


# Explanation
# Multiply by the factorial of the smaller number until the base case returns 1.
