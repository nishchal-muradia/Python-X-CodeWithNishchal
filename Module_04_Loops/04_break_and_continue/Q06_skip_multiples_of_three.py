# Q6. Skip Multiples of Three
# Question
# Write a program that reads a positive upper limit. Print the integers from 1 through the
# limit, except multiples of 3. Use continue to skip those numbers.
# Sample input
# 7
# Sample output
# 1 2 4 5 7

limit = int(input())
values = []
for number in range(1, limit + 1):
    if number % 3 == 0:
        continue
    values.append(str(number))
print(" ".join(values))


# Explanation
# continue jumps past the append for every multiple of three.
