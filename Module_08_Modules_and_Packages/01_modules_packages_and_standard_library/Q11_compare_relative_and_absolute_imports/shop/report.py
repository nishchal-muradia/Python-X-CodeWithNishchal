# Q11. Compare Relative and Absolute Imports
# Question
# Write a program with shop/__init__.py, shop/prices.py, and shop/report.py. In prices.py
# define total(price, quantity). In report.py import it with from .prices import total and
# print the total for 25 and 3. Run python -m shop.report; then change it to an absolute
# import and run again.
# Sample input
# Two runs from the project root
# Sample output
# Both runs print 75.

from .prices import total

print(total(25, 3))


# Explanation
# The leading dot imports prices from the same package. Run python -m shop.report here,
# then run python -m shop.report_absolute to see the absolute import produce the same
# result.
