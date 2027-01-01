# Q6. Build a Label
# Question
# Write a program that reads a short word and a repeat count from 1 to 5 on separate
# lines. Put brackets around the word using concatenation, then repeat the complete
# bracketed label using string multiplication.
# Sample input
# Go
# 3
# Sample output
# [Go][Go][Go]

word = input()
count = int(input())
label = "[" + word + "]"
print(label * count)


# Explanation
# Join the brackets and the word before repeating the whole label.
