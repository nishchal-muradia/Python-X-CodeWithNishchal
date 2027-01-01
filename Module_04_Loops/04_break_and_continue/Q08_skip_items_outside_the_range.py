# Q8. Skip Items Outside the Range
# Question
# Write a program that reads a nonempty line of space-separated integers. Use continue to
# skip values outside 1 through 10. Print the retained values in order, separated by
# spaces, or an empty line if none qualify.
# Sample input
# 0 10 -3 4 11 1
# Sample output
# 10 4 1

numbers = list(map(int, input().split()))
kept = []
for number in numbers:
    if number < 1 or number > 10:
        continue
    kept.append(str(number))
print(" ".join(kept))


# Explanation
# continue skips numbers below 1 or above 10, while preserving the order of the rest.
