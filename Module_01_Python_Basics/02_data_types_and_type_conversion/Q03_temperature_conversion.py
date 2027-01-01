# Q3. Temperature Conversion
# Question
# Write a program that reads a Celsius temperature as a decimal and converts it to
# Fahrenheit using F = C × 9/5 + 32. Print two digits after the decimal point.
# Sample input
# 25
# Sample output
# 77.00 F

celsius = float(input())
fahrenheit = celsius * 9 / 5 + 32
print(f"{fahrenheit:.2f} F")


# Explanation
# Multiply Celsius by 9/5, then add 32.
