# Q11. Armstrong Number
# Question
# Write a program that reads a nonnegative integer. Count its digits, raise each digit to
# that count, and add the results. Use while loops and arithmetic to work with the digits,
# treating 0 as one digit. Print Yes if the sum equals the original and No otherwise.
# Sample input
# 153
# Sample output
# Yes

number = int(input())
remaining = number
digits = 1
while remaining >= 10:
    remaining //= 10
    digits += 1

remaining = number
total = 0
while remaining > 0:
    digit = remaining % 10
    total += digit ** digits
    remaining //= 10

if total == number:
    print("Yes")
else:
    print("No")


# Explanation
# One loop counts digits. The other adds each digit raised to that count and compares the
# sum with the original.
