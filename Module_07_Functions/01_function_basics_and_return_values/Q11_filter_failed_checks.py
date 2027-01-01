# Q11. Filter Failed Checks
# Question
# Write a program that reads space-separated integer scores. Use filter() with a named
# function to keep scores below 40. Print the resulting list in input order.
# Sample input
# 45 39 40 18
# Sample output
# [39, 18]

def failed(score):
    return score < 40


scores = list(map(int, input().split()))
failed_scores = list(filter(failed, scores))
print(failed_scores)


# Explanation
# filter keeps the scores for which failed returns True, in their original order.
