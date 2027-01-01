# Q11. Any Late, All Submitted
# Question
# Write a program that reads a nonempty list of status words. Valid statuses are on_time,
# late and missing. Use any() to check for a late submission and all() to check whether
# every student submitted. Print the two Booleans on separate lines.
# Sample input
# on_time late on_time
# Sample output
# True
# True

statuses = input().split()
print(any(status == "late" for status in statuses))
print(all(status != "missing" for status in statuses))


# Explanation
# any detects one late status. all confirms every status is different from missing.
