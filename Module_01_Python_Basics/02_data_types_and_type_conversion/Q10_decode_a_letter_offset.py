# Q10. Decode a Letter Offset
# Question
# Write a program that reads one uppercase English letter and a signed integer offset on
# separate lines. Print the original code point with ord(), then print the letter at that
# offset using chr(). Assume the result stays between A and Z.
# Sample input
# C
# -2
# Sample output
# 67
# A

letter = input()
offset = int(input())
code = ord(letter)
print(code)
print(chr(code + offset))


# Explanation
# ord() gives the letter's code point. chr() converts the shifted number back to a letter.
