# Q7. Reverse an Integer
# Question
# Write a program that reads a nonnegative integer and reverses its digits using a while
# loop and arithmetic. Print the result as an integer, so leading zeroes in the reversal
# disappear.
# Sample input
# 1200
# Sample output
# 21

number = int(input())
reversed_number = 0
while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number //= 10
print(reversed_number)


# Explanation
# Take the last digit with %, then append it to the result by multiplying the result by 10
# first.
