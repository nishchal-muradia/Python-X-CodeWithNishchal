# Q6. Find a Recursive Base Case
# Question
# Write a recursive function that counts the characters in a word without calling len().
# Return 0 for an empty string and otherwise remove its first character before the next
# call. Assume at most 30 characters.
# Sample input
# loops
# Sample output
# 5

def count_characters(word):
    if word == "":
        return 0
    return 1 + count_characters(word[1:])


print(count_characters(input()))


# Explanation
# Count one character and pass the remaining slice to the next call. An empty slice adds
# zero.
