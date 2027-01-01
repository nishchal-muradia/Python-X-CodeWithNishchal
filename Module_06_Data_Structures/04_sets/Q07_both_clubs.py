# Q7. Both Clubs
# Question
# Write a program that reads two lines of space-separated names, one line per club. Print
# the names that occur in both clubs as a sorted list. Each name contains one word.
# Sample input
# Ria Dev Kabir
# Ira Dev Ria
# Sample output
# ['Dev', 'Ria']

first_club = set(input().split())
second_club = set(input().split())
print(sorted(first_club & second_club))


# Explanation
# The intersection contains only names present in both sets.
