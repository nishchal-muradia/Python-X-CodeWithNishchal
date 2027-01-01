# Q2. Append a Journal Entry
# Question
# Write a program that reads a file path and one line of journal text. Append the entry
# and a newline without removing existing lines. Assume the existing file ends with a
# newline or is empty.
# Sample input
# journal.txt contains "Monday\n". New entry: Tuesday
# Sample output
# journal.txt now contains "Monday\nTuesday\n".

path = input()
entry = input()
with open(path, "a", encoding="utf-8") as file:
    file.write(entry + "\n")


# Explanation
# Append mode adds the new entry at the end of the file.
