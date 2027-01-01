# Q6. Count the Digits
# Question
# Write a program that reads a nonnegative integer and counts its digits using a while
# loop and floor division. Treat 0 as one digit.
# Sample input
# 1008
# Sample output
# 4

number = int(input())
digits = 0
if number == 0:
    digits = 1
while number > 0:
    digits += 1
    number //= 10
print(digits)


# Explanation
# Floor-dividing by 10 removes one digit each time. Handle zero as a one-digit number.
