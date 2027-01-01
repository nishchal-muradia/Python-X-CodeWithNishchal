# Q9. Overwrite One Character In Place
# Question
# Write a program that opens an existing one-line ASCII file in r+ mode, moves to the
# beginning and overwrites only the first character with the supplied replacement. Reopen
# and print the resulting line.
# Sample input
# File contains "cat\n". Replacement: b
# Sample output
# bat

path = input()
replacement = input()
with open(path, "r+", encoding="ascii") as file:
    file.seek(0)
    file.write(replacement)

with open(path, encoding="ascii") as file:
    print(file.readline().rstrip("\n"))


# Explanation
# r+ allows writing without clearing the existing file. At position zero, one ASCII
# character replaces the first byte.
