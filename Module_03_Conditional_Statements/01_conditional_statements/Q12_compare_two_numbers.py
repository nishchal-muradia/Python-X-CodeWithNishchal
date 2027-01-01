# Q12. Compare Two Numbers
# Question
# Write a program that reads two integers. Print First when the first is larger, Second
# when the second is larger, or Equal when they match.
# Sample input
# 12 12
# Sample output
# Equal

first_text, second_text = input().split()
first = int(first_text)
second = int(second_text)
if first > second:
    print("First")
elif second > first:
    print("Second")
else:
    print("Equal")


# Explanation
# If neither number is greater, the two numbers are equal.
