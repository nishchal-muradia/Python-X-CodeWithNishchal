# Q14. Most Common Word
# Question
# Write a program that reads at least one lowercase word, separated by spaces. Count the
# words with a dictionary. Print the most frequent word and its count. When frequencies
# tie, choose the alphabetically first word.
# Sample input
# tea coffee tea coffee milk
# Sample output
# coffee 2

words = input().split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

best_word = ""
best_count = 0
for word in sorted(counts):
    if counts[word] > best_count:
        best_word = word
        best_count = counts[word]
print(best_word, best_count)


# Explanation
# Visit keys alphabetically and replace the winner only for a strictly higher count.
