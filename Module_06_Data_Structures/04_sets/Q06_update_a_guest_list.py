# Q6. Update a Guest List
# Question
# Write a program that uses the fixed guest set shown. Add Kabir, remove Ria with
# remove(), and call discard() for Zara, who is absent. Print the remaining guests as a
# sorted list.
# Sample input
# Fixed set: {'Ria', 'Dev'}
# Sample output
# ['Dev', 'Kabir']

guests = {"Ria", "Dev"}
guests.add("Kabir")
guests.remove("Ria")
guests.discard("Zara")
print(sorted(guests))


# Explanation
# remove deletes a known item. discard can safely be called with an absent item.
