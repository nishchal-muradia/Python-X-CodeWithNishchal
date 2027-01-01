# Q2. Keep Passing Scores
# Question
# Write a program that reads space-separated integer scores and uses a list comprehension
# to keep scores of at least 40. Print the new list in input order, including repeated
# scores.
# Sample input
# 23 40 62 39
# Sample output
# [40, 62]

scores = list(map(int, input().split()))
passing = [score for score in scores if score >= 40]
print(passing)


# Explanation
# The condition at the end of the comprehension filters the input.
