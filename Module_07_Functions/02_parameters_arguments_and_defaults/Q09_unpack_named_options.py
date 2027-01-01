# Q9. Unpack Named Options
# Question
# Define format_name(first, last) to join the names with a space. Pass the given names as
# a dictionary using ** and print the result.
# Sample input
# First: Dev. Last: Shah
# Sample output
# Dev Shah

def format_name(first, last):
    return first + " " + last


names = {"first": "Dev", "last": "Shah"}
print(format_name(**names))


# Explanation
# Double stars unpack dictionary keys into corresponding parameter names.
