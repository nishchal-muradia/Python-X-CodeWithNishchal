# Q6. First Unique Letter
# Question
# Write a program that reads a nonempty lowercase word and prints the first letter that
# appears exactly once. Print None if all letters repeat.
# Sample input
# swiss
# Sample output
# w

word = input()
answer = "None"
for letter in word:
    if word.count(letter) == 1:
        answer = letter
        break
print(answer)


# Explanation
# Check the letters in input order and stop at the first one with a count of one.
