# Q7. Add Two Integers
# Question
# Write a program that reads two space-separated integers and prints their numeric sum.
# Try a second input with a negative number.
# Sample input
# 12 8
# Sample output
# 20

first_text, second_text = input().split()
first = int(first_text)
second = int(second_text)
print(first + second)


# Explanation
# Convert both inputs to integers before adding them.
