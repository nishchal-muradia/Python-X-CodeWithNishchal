# Q12. Last In, First Out
# Question
# Write a program that reads at least two space-separated parcel IDs into a list. Use
# pop() without an index to remove the last parcel. Print the removed ID and then the
# remaining list.
# Sample input
# A1 B2 C3
# Sample output
# C3
# ['A1', 'B2']

parcels = input().split()
removed = parcels.pop()
print(removed)
print(parcels)


# Explanation
# pop() returns and removes the last element when no index is given.
