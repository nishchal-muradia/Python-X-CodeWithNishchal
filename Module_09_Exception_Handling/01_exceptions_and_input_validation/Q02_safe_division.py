# Q2. Safe Division
# Question
# Write a program that reads two integer strings on separate lines. Print their quotient
# to two decimal places. Print Invalid integer if either conversion fails, or Cannot
# divide by zero if the second value is zero.
# Sample input
# 12
# 0
# Sample output
# Cannot divide by zero

first = input()
second = input()
try:
    quotient = int(first) / int(second)
    print(f"{quotient:.2f}")
except ValueError:
    print("Invalid integer")
except ZeroDivisionError:
    print("Cannot divide by zero")


# Explanation
# Handle a failed integer conversion and a zero divisor with separate error messages.
