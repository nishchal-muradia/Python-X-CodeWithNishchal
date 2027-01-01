# Q4. Uppercase Alphabet
# Question
# Use if statements. Read one English letter and check whether it is uppercase.
# Sample input
# A
# Sample output
# Uppercase

letter = input()
if len(letter) != 1 or not letter.isascii() or not letter.isalpha():
    print("Invalid input")
if len(letter) == 1 and "A" <= letter <= "Z":
    print("Uppercase")
if len(letter) == 1 and "a" <= letter <= "z":
    print("Not uppercase")


# Explanation
# Only single letters from A through Z are uppercase English letters.
