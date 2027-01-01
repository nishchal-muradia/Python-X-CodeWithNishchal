# Q6. Excellent Marks
# Question
# Use if statements. Read marks from 0 to 100 and print Excellent only for marks of at
# least 90.
# Sample input
# 90
# Sample output
# Excellent

try:
    marks = int(input())
except ValueError:
    print("Invalid input")
else:
    if marks < 0 or marks > 100:
        print("Invalid input")
    if 90 <= marks <= 100:
        print("Excellent")


# Explanation
# Validate the marks, then check whether they lie in the excellent range.
