# Q7. Passing Score
# Question
# Write a program that reads a score from 0 to 100. Print Pass for a score of 40 or above,
# or Fail otherwise.
# Sample input
# 40
# Sample output
# Pass

score = int(input())
if score >= 40:
    print("Pass")
else:
    print("Fail")


# Explanation
# A score of 40 belongs to the passing group.
