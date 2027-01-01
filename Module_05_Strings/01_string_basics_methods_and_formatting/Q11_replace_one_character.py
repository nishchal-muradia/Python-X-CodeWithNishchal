# Q11. Replace One Character
# Question
# Write a program that reads a nonempty word and a replacement letter on separate lines.
# Use slicing and concatenation to build a new string with its first letter replaced.
# Print the original and the new string on separate lines.
# Sample input
# cat
# b
# Sample output
# cat
# bat

word = input()
letter = input()
new_word = letter + word[1:]
print(word)
print(new_word)


# Explanation
# Join the new letter to the slice after the first character.
