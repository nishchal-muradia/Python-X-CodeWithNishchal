# Q9. Starts and Ends Checks
# Question
# Write a program that reads a filename and prints two Booleans on one line. The first
# checks for the exact prefix "report_". The second checks for ".csv" at the end, ignoring
# case.
# Sample input
# report_Jan.CSV
# Sample output
# True True

filename = input()
print(filename.startswith("report_"), filename.lower().endswith(".csv"))


# Explanation
# Check the original prefix, then lowercase the name for the extension check.
