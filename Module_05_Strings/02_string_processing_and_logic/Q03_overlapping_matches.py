# Q3. Overlapping Matches
# Question
# Write a program that reads a text and a nonempty search term on separate lines. Count
# every starting position where the term appears, including overlapping occurrences.
# Matching is case-sensitive.
# Sample input
# banana
# ana
# Sample output
# 2

text = input()
term = input()
count = 0
for start in range(len(text) - len(term) + 1):
    if text[start:start + len(term)] == term:
        count += 1
print(count)


# Explanation
# Move the starting position by one each time so overlapping matches are also counted.
