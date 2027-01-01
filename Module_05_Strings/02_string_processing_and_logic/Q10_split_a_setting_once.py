# Q10. Split a Setting Once
# Question
# Write a program that reads a setting line containing at least one equals sign. Split at
# the first equals sign only, trim surrounding whitespace from both parts and print the
# key and value on separate lines.
# Sample input
# title = A=B
# Sample output
# title
# A=B

setting = input()
key, value = setting.split("=", 1)
print(key.strip())
print(value.strip())


# Explanation
# The second argument limits split to one cut. strip trims the spaces around each part.
