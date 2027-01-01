# Q4. Retry Until Valid
# Question
# Write a program that reads one line at a time until it can convert an input to an
# integer. Print Try again for invalid text. When conversion works, print the integer and
# stop. Expect a valid integer eventually.
# Sample input
# no
# 2.5
# -3
# Sample output
# Try again
# Try again
# -3

while True:
    try:
        number = int(input())
    except ValueError:
        print("Try again")
    else:
        print(number)
        break


# Explanation
# An invalid conversion prints a message and goes around the loop again. A valid one
# reaches break.
