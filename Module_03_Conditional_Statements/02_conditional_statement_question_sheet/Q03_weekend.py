# Q3. Weekend
# Question
# Use if statements. Read a day and print Weekend only for Saturday or Sunday.
# Sample input
# Saturday
# Sample output
# Weekend

day = input().strip().lower()
if not (day in ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")):
    print("Invalid input")
if day == "saturday" or day == "sunday":
    print("Weekend")


# Explanation
# Lowercase the day before checking the two weekend names.
