# Q5. Conversion Report
# Question
# Write a program that reads a decimal string and converts it with float(). Use an except
# clause for invalid input, an else clause to print the value to two decimal places on
# success, and a finally clause to always print Finished.
# Sample input
# 6.25
# Sample output
# Value: 6.25
# Finished

text = input()
try:
    value = float(text)
except ValueError:
    print("Invalid decimal")
else:
    print(f"Value: {value:.2f}")
finally:
    print("Finished")


# Explanation
# else runs when conversion succeeds. finally runs whether it succeeds or fails.
