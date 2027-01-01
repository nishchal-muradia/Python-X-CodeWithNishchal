# Q10. First Fibonacci Terms
# Question
# Write a program that reads a nonnegative count and prints exactly that many Fibonacci
# terms, starting with 0 and 1 and adding the previous two terms each time. Print an empty
# line for count 0.
# Sample input
# 6
# Sample output
# 0 1 1 2 3 5

count = int(input())
first = 0
second = 1
terms = []
for index in range(count):
    terms.append(str(first))
    next_term = first + second
    first = second
    second = next_term
print(" ".join(terms))


# Explanation
# Save the current term, then shift forward to the next pair of terms.
