# Q8. At Least One Workshop
# Question
# Write a program that reads three attendance lines containing space-separated names, with
# blank lines allowed. Print a sorted list of everyone who attended at least one workshop,
# once per name.
# Sample input
# Asha Dev
# Dev
# Ira Asha
# Sample output
# ['Asha', 'Dev', 'Ira']

first = set(input().split())
second = set(input().split())
third = set(input().split())
print(sorted(first | second | third))


# Explanation
# The union combines all members, keeping each name once.
