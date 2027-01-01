# Q7. Skip Blank Lines
# Question
# Write a program that reads a positive count followed by that many lines. Use continue to
# skip empty or whitespace-only lines. For each other line, print its length after
# trimming surrounding whitespace.
# Sample input
# 3
# hello
# (blank line)
# cat
# Sample output
# 5
# 3

count = int(input())
for index in range(count):
    line = input().strip()
    if not line:
        continue
    print(len(line))


# Explanation
# Trim each line first, then skip it if no characters remain.
