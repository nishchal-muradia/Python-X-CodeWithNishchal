# Q8. Decode Three Integer Literals
# Question
# Write a program that assigns the literals 0b1010, 0o12 and 0xA to three variables. Print
# their decimal values, then print whether all three are equal.
# Sample input
# Fixed literals: 0b1010, 0o12, 0xA
# Sample output
# 10 10 10
# True

binary = 0b1010
octal = 0o12
hexadecimal = 0xA
print(binary, octal, hexadecimal)
print(binary == octal == hexadecimal)


# Explanation
# Binary, octal and hexadecimal literals can represent the same integer.
