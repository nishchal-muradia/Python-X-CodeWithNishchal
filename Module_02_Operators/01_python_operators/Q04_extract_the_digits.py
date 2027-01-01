# Q4. Extract the Digits
# Question
# Write a program that reads a three-digit positive integer. Use // and % to extract its
# hundreds, tens and ones digits. Print the digits, then print their sum.
# Sample input
# 507
# Sample output
# 5 0 7
# Sum: 12

number = int(input())
hundreds = number // 100
tens = number // 10 % 10
ones = number % 10
print(hundreds, tens, ones)
print("Sum:", hundreds + tens + ones)


# Explanation
# Floor division removes digits from the right. Taking the remainder by 10 keeps the last
# digit.
