# Q7. Separate the Conversion
# Question
# Write a program using conversions.py and main.py. Put km_to_metres(km) in the first
# file. Import it into the second, read a decimal kilometre value and print the returned
# metres with one decimal place.
# Sample input
# Run main.py with input 1.25
# Sample output
# 1250.0

from conversions import km_to_metres

kilometres = float(input())
print(f"{km_to_metres(kilometres):.1f}")


# Explanation
# main.py imports the conversion function from conversions.py and handles the input and
# output.
