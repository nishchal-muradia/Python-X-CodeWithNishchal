# Q36. Vowel or Consonant
# Question
# Use match-case. Match one English letter to Vowel or Consonant.
# Sample input
# B
# Sample output
# Consonant

letter = input().lower()
match letter:
    case "a" | "e" | "i" | "o" | "u":
        print("Vowel")
    case _ if len(letter) == 1 and "a" <= letter <= "z":
        print("Consonant")
    case _:
        print('Invalid input')


# Explanation
# Group the vowels with a vertical bar. A guard checks whether the remaining input is one
# English letter.
