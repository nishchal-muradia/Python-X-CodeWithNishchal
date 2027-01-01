# Q8. Validate a Grade
# Question
# Write a program with grade(score) that raises ValueError with Score out of range for
# values outside 0 to 100. Return Pass for scores of at least 40 and Fail otherwise. Read
# a valid integer string and print the return value or caught message.
# Sample input
# 101
# Sample output
# Score out of range

def grade(score):
    if score < 0 or score > 100:
        raise ValueError("Score out of range")
    if score >= 40:
        return "Pass"
    return "Fail"


score = int(input())
try:
    print(grade(score))
except ValueError as error:
    print(error)


# Explanation
# Reject scores outside 0 through 100 before deciding whether they pass.
