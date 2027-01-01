# Q4. Count Lines and Words
# Question
# Write a program that reads the path of an existing text file. Count all lines, including
# blank ones, and the total number of whitespace-separated words. Print both counts.
# Sample input
# File contains "red blue\n\ngreen\n"
# Sample output
# Lines: 3
# Words: 3

path = input()
lines = 0
words = 0
with open(path, encoding="utf-8") as file:
    for line in file:
        lines += 1
        words += len(line.split())
print("Lines:", lines)
print("Words:", words)


# Explanation
# Count every line read. split() counts only the words in that line.
