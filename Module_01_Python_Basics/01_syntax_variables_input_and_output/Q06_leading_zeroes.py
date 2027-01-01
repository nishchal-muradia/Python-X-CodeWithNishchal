# Q6. Leading Zeroes
# Question
# Write a program that reads a ticket code made of digits. Print the original code and
# then its integer value. Try a code that starts with zeroes.
# Sample input
# 0047
# Sample output
# Code: 0047
# Number: 47

code = input()
print("Code:", code)
print("Number:", int(code))


# Explanation
# The string preserves the leading zeroes. Converting it to an integer gives the numeric
# value.
