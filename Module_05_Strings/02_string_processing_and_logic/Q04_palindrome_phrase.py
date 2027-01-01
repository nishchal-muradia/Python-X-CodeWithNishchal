# Q4. Palindrome Phrase
# Question
# Write a program that reads a line containing at least one English letter, plus optional
# spaces and punctuation. Keep only the letters and ignore case. Print Yes if the cleaned
# text reads the same backward, or No otherwise.
# Sample input
# Never odd or even!
# Sample output
# Yes

text = input()
cleaned = ""
for letter in text:
    if letter.isalpha():
        cleaned += letter.lower()

if cleaned == cleaned[::-1]:
    print("Yes")
else:
    print("No")


# Explanation
# Build a lowercase string of letters and compare it with its reverse.
