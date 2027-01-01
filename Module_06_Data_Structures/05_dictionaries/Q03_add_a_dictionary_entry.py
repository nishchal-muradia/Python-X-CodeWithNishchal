# Q3. Add a Dictionary Entry
# Question
# Start with the dictionary shown. Read a new subject and its integer score on separate
# lines and add them as a new entry. Print the new value and the dictionary size.
# Sample input
# Scores: {'math': 70}. Input: english
# 82
# Sample output
# 82
# 2

scores = {"math": 70}
subject = input()
scores[subject] = int(input())
print(scores[subject])
print(len(scores))


# Explanation
# Assigning to a new key adds one entry to the dictionary.
