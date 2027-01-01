# Q17. Report Card Lookup
# Question
# Write a program using a dictionary keyed by student ID. Each record stores a name, maths
# score and English score. Read an ID, then print the name and total score, or Not found.
# Sample input
# Records: S1 Anaya 80 90, S2 Dev 75 84. Query: S2
# Sample output
# Dev 159

students = {
    "S1": {"name": "Anaya", "math": 80, "english": 90},
    "S2": {"name": "Dev", "math": 75, "english": 84},
}
student_id = input()
if student_id in students:
    record = students[student_id]
    print(record["name"], record["math"] + record["english"])
else:
    print("Not found")


# Explanation
# Find the record by ID and add the two scores from that record.
