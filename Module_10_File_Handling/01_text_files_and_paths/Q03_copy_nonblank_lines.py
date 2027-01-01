# Q3. Copy Nonblank Lines
# Question
# Write a program that reads distinct source and destination paths on separate lines. Open
# both files using with. Copy only lines containing a non-whitespace character, preserving
# the copied line's spacing and newline.
# Sample input
# Source file contains "red\n   \nblue\n". Destination: clean.txt
# Sample output
# clean.txt contains "red\nblue\n".

source_path = input()
destination_path = input()
with open(source_path, encoding="utf-8", newline="") as source:
    with open(destination_path, "w", encoding="utf-8", newline="") as destination:
        for line in source:
            if line.strip():
                destination.write(line)


# Explanation
# Use strip only to check whether the line is blank. Write the original line to preserve
# its spacing.
