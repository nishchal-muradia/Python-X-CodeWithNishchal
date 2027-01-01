# Q10. Greatest Common Divisor
# Question
# Write a program that reads two positive integers. Repeatedly replace the pair with the
# second number and the remainder of the first divided by the second until the second
# becomes zero. Print the remaining first number.
# Sample input
# 48 18
# Sample output
# 6

first_text, second_text = input().split()
first = int(first_text)
second = int(second_text)
while second != 0:
    remainder = first % second
    first = second
    second = remainder
print(first)


# Explanation
# Replacing the pair with the second value and the remainder keeps the same greatest
# common divisor.
