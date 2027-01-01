# Q7. Named Report Fields
# Question
# Define show_fields(**fields). Print each key and value, sorting by key. Call it with the
# given keyword arguments.
# Sample input
# Fixed fields: name="Ria", city="Udaipur"
# Sample output
# city=Udaipur
# name=Ria

def show_fields(**fields):
    for key in sorted(fields):
        print(f"{key}={fields[key]}")


show_fields(name="Ria", city="Udaipur")


# Explanation
# Double stars collect keyword arguments in a dictionary. Sort its keys before printing.
