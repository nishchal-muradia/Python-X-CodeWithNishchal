# Q8. Water Level
# Question
# Write a program that reads the current number of litres and the target number as two
# nonnegative integers. Print Target reached if the current amount is at least the target.
# Otherwise print Needed followed by the difference.
# Sample input
# 7 10
# Sample output
# Needed: 3

current_text, target_text = input().split()
current = int(current_text)
target = int(target_text)
if current >= target:
    print("Target reached")
else:
    print("Needed:", target - current)


# Explanation
# Subtract the current amount from the target only when more water is needed.
