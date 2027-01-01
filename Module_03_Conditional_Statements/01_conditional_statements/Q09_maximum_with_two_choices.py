# Q9. Maximum with Two Choices
# Question
# Write a program that reads two integers. Use if-else to print the larger value. If the
# values are equal, print that value once.
# Sample input
# -2 -8
# Sample output
# -2

first_text, second_text = input().split()
first = int(first_text)
second = int(second_text)
if first >= second:
    print(first)
else:
    print(second)


# Explanation
# If the first value is at least as large, print it. Otherwise the second value is larger.
