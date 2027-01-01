# Q5. Independent Closure Counters
# Question
# Write a program with make_counter(start) returning a nested function that increases and
# returns its own count using nonlocal. Create two counters from the two input integers.
# Call the first twice, the second once, then the first once more. Print each returned
# value.
# Sample input
# 0 10
# Sample output
# 1
# 2
# 11
# 3

def make_counter(start):
    count = start

    def increase():
        nonlocal count
        count += 1
        return count

    return increase


first_start, second_start = map(int, input().split())
first = make_counter(first_start)
second = make_counter(second_start)
print(first())
print(first())
print(second())
print(first())


# Explanation
# nonlocal lets the inner function update the count from its own call to make_counter.
