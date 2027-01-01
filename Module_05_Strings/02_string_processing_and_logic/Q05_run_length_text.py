# Q5. Run-Length Text
# Question
# Write a program that reads a string containing lowercase English letters. For each
# consecutive run, print its letter followed by its count. For an empty string print an
# empty line.
# Sample input
# aaabbcca
# Sample output
# a3b2c2a1

text = input()
result = ""
previous = ""
count = 0
for letter in text:
    if letter == previous:
        count += 1
    else:
        if count > 0:
            result += previous + str(count)
        previous = letter
        count = 1
if count > 0:
    result += previous + str(count)
print(result)


# Explanation
# Keep a count for the current letter. Save the finished run when the letter changes, and
# save the last run after the loop.
