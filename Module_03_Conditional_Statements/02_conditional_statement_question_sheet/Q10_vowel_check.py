# Q10. Vowel Check
# Question
# Use if statements. Read one English letter and print Vowel only for a vowel in either
# case.
# Sample input
# E
# Sample output
# Vowel

letter = input().lower()
if len(letter) != 1 or not "a" <= letter <= "z":
    print("Invalid input")
if letter in ("a", "e", "i", "o", "u"):
    print("Vowel")


# Explanation
# Lowercase the input before checking the five vowels.
