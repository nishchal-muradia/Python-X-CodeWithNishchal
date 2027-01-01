# Q6. Search a Notes File
# Question
# Write a program that reads an existing file path and a nonempty search term. Print the
# one-based line number of each line containing the term, ignoring case. Print each
# matching line number once, or None if there are no matches.
# Sample input
# File contains "Bring tea\nMake coffee\nTea for two\n". Search: tea
# Sample output
# 1
# 3

path = input()
term = input().lower()
found = False
with open(path, encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        if term in line.lower():
            print(line_number)
            found = True
if not found:
    print("None")


# Explanation
# Lowercase both sides before searching. enumerate starts the line numbers at 1.
