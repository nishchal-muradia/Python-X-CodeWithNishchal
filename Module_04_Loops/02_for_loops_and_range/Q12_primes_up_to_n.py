# Q12. Primes Up to N
# Question
# Write a program that reads a nonnegative integer and prints the prime numbers from 2
# through that value. For each candidate, check whether any integer from 2 up to one less
# than the candidate divides it. Print None when there are no primes.
# Sample input
# 10
# Sample output
# 2 3 5 7

limit = int(input())
primes = []
for candidate in range(2, limit + 1):
    is_prime = True
    for divisor in range(2, candidate):
        if candidate % divisor == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(str(candidate))

if primes:
    print(" ".join(primes))
else:
    print("None")


# Explanation
# A candidate is prime if none of the smaller integers starting at 2 divides it.
