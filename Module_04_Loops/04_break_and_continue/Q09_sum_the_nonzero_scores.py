# Q9. Sum the Nonzero Scores
# Question
# Write a program that reads space-separated integer scores. Use continue to skip zeros.
# Add the remaining scores and print the total.
# Sample input
# 8 0 5 0 -2
# Sample output
# 11

scores = list(map(int, input().split()))
total = 0
for score in scores:
    if score == 0:
        continue
    total += score
print(total)


# Explanation
# A zero score skips the addition. All other scores are added to the total.
