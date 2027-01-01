# Q8. Match Names and Marks
# Question
# Write a program that reads a line of names and a line of integer scores. If the two
# lines contain different numbers of entries, print Length mismatch. Otherwise use zip()
# to print each name with its score.
# Sample input
# Ria Dev
# 82 76
# Sample output
# Ria 82
# Dev 76

names = input().split()
scores = list(map(int, input().split()))
if len(names) != len(scores):
    print("Length mismatch")
else:
    for name, score in zip(names, scores):
        print(name, score)


# Explanation
# Check lengths first because zip stops when the shorter list runs out.
