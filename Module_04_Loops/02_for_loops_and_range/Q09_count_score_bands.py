# Q9. Count Score Bands
# Question
# Write a program that reads a nonnegative number of scores, then reads that many integer
# scores on separate lines. Count how many scores are below 40 and how many are at least
# 40.
# Sample input
# 4
# 39
# 40
# 60
# 15
# Sample output
# Below 40: 2
# At least 40: 2

count = int(input())
below = 0
passing = 0
for index in range(count):
    score = int(input())
    if score < 40:
        below += 1
    else:
        passing += 1
print("Below 40:", below)
print("At least 40:", passing)


# Explanation
# Each score increases exactly one of the two counters.
