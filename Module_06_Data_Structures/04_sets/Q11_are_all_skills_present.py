# Q11. Are All Skills Present?
# Question
# Write a program that reads the required skills on the first line and a candidate's
# skills on the second. Use a subset check to print a Boolean. A blank requirements line
# means no skills are required.
# Sample input
# python sql
# git python sql
# Sample output
# True

required = set(input().split())
candidate = set(input().split())
print(required.issubset(candidate))


# Explanation
# issubset checks that every required skill is among the candidate's skills.
