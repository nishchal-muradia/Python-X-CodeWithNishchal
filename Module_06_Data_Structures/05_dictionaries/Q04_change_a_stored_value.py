# Q4. Change a Stored Value
# Question
# Start with the dictionary shown. Read a new integer maths score, update the existing
# math key, then print that value and the unchanged English score.
# Sample input
# Scores: {'math': 70, 'english': 82}. Input: 85
# Sample output
# Math: 85
# English: 82

scores = {"math": 70, "english": 82}
scores["math"] = int(input())
print("Math:", scores["math"])
print("English:", scores["english"])


# Explanation
# Assigning to an existing key replaces only that key's value.
