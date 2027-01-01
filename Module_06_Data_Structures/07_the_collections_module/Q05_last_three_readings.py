# Q5. Last Three Readings
# Question
# Write a program that reads one line of space-separated integers. Use a bounded deque to
# keep only the last three. Print those values as a list, oldest first. A blank line
# produces an empty list.
# Sample input
# 12 15 18 20 25
# Sample output
# [18, 20, 25]

from collections import deque

readings = list(map(int, input().split()))
recent = deque(readings, maxlen=3)
print(list(recent))


# Explanation
# When a bounded deque is full, adding a new reading drops the oldest one.
