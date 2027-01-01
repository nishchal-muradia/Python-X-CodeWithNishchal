# Q8. Import Without Running a Demo
# Question
# Write a program in prices.py with a total(price, quantity) function. Add a demo that
# prints the total for 12 and 3 only when that file is run directly. Create main.py that
# imports the function and prints the total for 5 and 4.
# Sample input
# Run prices.py, then run main.py
# Sample output
# prices.py prints 36; main.py prints only 20.

from prices import total

print(total(5, 4))


# Explanation
# The demo in prices.py runs when that file is executed directly. Importing total runs
# only the print statement in this file.
