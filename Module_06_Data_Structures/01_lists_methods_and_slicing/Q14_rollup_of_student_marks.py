# Q14. Rollup of Student Marks
# Question
# Write a program that reads a nonempty list of integer marks from 0 to 100. Print count,
# sum, average to two decimal places, minimum and maximum in the format shown.
# Sample input
# 72 90 48
# Sample output
# Count: 3
# Total: 210
# Average: 70.00
# Min: 48
# Max: 90

marks = list(map(int, input().split()))
count = len(marks)
total = sum(marks)
print("Count:", count)
print("Total:", total)
print(f"Average: {total / count:.2f}")
print("Min:", min(marks))
print("Max:", max(marks))


# Explanation
# Compute the total and count once, then divide them for the average.
