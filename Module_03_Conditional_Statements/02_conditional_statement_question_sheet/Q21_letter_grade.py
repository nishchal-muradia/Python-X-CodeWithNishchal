# Q21. Letter Grade
# Question
# Use an if-elif-else chain. Read marks and print A for at least 90, B for at least 80, C
# for at least 70, D for at least 60, or F below 60.
# Sample input
# 79
# Sample output
# C

try:
    marks = int(input())
except ValueError:
    print("Invalid input")
else:
    if marks < 0 or marks > 100:
        print("Invalid input")
    else:
        if marks >= 90:
            print('A')
        elif marks >= 80:
            print('B')
        elif marks >= 70:
            print('C')
        elif marks >= 60:
            print('D')
        else:
            print('F')


# Explanation
# The first matching cutoff determines the grade.
