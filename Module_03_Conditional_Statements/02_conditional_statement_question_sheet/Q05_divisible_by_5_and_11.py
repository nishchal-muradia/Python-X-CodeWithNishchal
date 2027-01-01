# Q5. Divisible by 5 and 11
# Question
# Use if statements. Read an integer and check if it is divisible by both 5 and 11.
# Sample input
# 55
# Sample output
# Divisible by both 5 and 11

try:
    number = int(input())
except ValueError:
    print("Invalid input")
else:
    if number % 5 == 0 and number % 11 == 0:
        print("Divisible by both 5 and 11")
    if number % 5 != 0 or number % 11 != 0:
        print("Not divisible by both 5 and 11")


# Explanation
# Both remainders need to be zero for the number to be divisible by both values.
