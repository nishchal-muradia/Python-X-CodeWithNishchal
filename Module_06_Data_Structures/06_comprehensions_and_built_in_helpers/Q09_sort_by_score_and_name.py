# Q9. Sort by Score and Name
# Question
# Write a program that reads a count followed by that many lines of one name and one
# integer score. Store the records as tuples and use sorted() with a key to rank by score
# descending, breaking ties by name ascending.
# Sample input
# 3
# Zara 80
# Asha 80
# Dev 92
# Sample output
# Dev 92
# Asha 80
# Zara 80

def ranking_key(record):
    name, score = record
    return -score, name


count = int(input())
records = []
for index in range(count):
    name, score = input().split()
    records.append((name, int(score)))

for name, score in sorted(records, key=ranking_key):
    print(name, score)


# Explanation
# Sort by negative score first so higher scores come earlier, then by name for ties.
