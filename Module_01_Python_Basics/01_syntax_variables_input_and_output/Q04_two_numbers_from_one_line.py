# Q4. Two Numbers from One Line
# Question
# Write a program that reads two space-separated integers from one line. Print the first
# number and then the second number on separate lines. Include a negative number in your
# test.
# Sample input
# -4 12
# Sample output
# -4
# 12

first, second = input().split()
print(int(first))
print(int(second))


# Explanation
# Split the line into two pieces and convert each piece to an integer.
