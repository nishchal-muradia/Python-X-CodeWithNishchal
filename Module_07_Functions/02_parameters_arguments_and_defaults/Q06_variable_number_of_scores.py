# Q6. Variable Number of Scores
# Question
# Write a program that defines sum_scores(*scores) to return the sum of any number of
# scores. Read one line of space-separated integers and unpack them into the call. Print 0
# for a blank line.
# Sample input
# 5 10 15
# Sample output
# 30

def sum_scores(*scores):
    return sum(scores)


scores = list(map(int, input().split()))
print(sum_scores(*scores))


# Explanation
# The star in the call unpacks the input list. The star in the definition collects the
# arguments into scores.
