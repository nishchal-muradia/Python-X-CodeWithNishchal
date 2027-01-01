# Q6. Replace a Word
# Question
# Write a program that reads a sentence made of space-separated words, then a target word
# and a replacement word on separate lines. Replace only whole, case-sensitive matches.
# Sample input
# red redwood red
# red
# blue
# Sample output
# blue redwood blue

words = input().split()
target = input()
replacement = input()
for index in range(len(words)):
    if words[index] == target:
        words[index] = replacement
print(" ".join(words))


# Explanation
# Compare whole words one at a time so words such as redwood are left alone.
