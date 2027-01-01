# Q2. Vowels and Consonants
# Question
# Write a program that reads a line containing English letters, spaces and punctuation.
# Ignore nonletters; count A, E, I, O and U in either case as vowels and all other letters
# as consonants.
# Sample input
# Hello, Dev!
# Sample output
# Vowels: 3
# Consonants: 5

text = input().lower()
vowels = 0
consonants = 0
for letter in text:
    if letter.isalpha():
        if letter in "aeiou":
            vowels += 1
        else:
            consonants += 1
print("Vowels:", vowels)
print("Consonants:", consonants)


# Explanation
# Convert to lowercase before checking the vowels. Count other letters as consonants.
