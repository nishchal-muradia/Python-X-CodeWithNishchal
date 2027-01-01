# Q12. No Shared Registrations
# Question
# Write a program that reads two lines of space-separated badge IDs and uses isdisjoint()
# to print whether the groups have no common IDs. Blank lines are allowed.
# Sample input
# P1 P2
# P3 P2
# Sample output
# False

first = set(input().split())
second = set(input().split())
print(first.isdisjoint(second))


# Explanation
# isdisjoint returns True when the sets have no common item.
