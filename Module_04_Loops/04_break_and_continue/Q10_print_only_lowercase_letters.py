# Q10. Print Only Lowercase Letters
# Question
# Write a program that reads a line of ASCII text. Loop through the characters and use
# continue to skip anything outside a through z. Print the remaining letters in their
# original order on one line.
# Sample input
# Ria 12!
# Sample output
# ia

text = input()
result = ""
for letter in text:
    if not "a" <= letter <= "z":
        continue
    result += letter
print(result)


# Explanation
# Skip each character outside the lowercase English range and keep the others in order.
