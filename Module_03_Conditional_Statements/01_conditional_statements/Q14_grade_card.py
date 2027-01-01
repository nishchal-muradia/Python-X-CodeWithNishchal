# Q14. Grade Card
# Question
# Write a program that reads an integer score. Print Invalid score outside 0 through 100.
# Otherwise print A from 90, B from 75, C from 60, D from 40 and F below 40.
# Sample input
# 75
# Sample output
# B

score = int(input())
if score < 0 or score > 100:
    print("Invalid score")
elif score >= 90:
    print("A")
elif score >= 75:
    print("B")
elif score >= 60:
    print("C")
elif score >= 40:
    print("D")
else:
    print("F")


# Explanation
# Reject scores outside 0 to 100, then check grade cutoffs from highest to lowest.
