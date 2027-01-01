# Q4. Discard One Item
# Question
# Start with the set shown. Read an item and use discard() to remove it. Print the
# remaining items as a sorted list. The program should also handle an item that is absent.
# Sample input
# Set: {'pen', 'book', 'bag'}. Input: book
# Sample output
# ['bag', 'pen']

items = {"pen", "book", "bag"}
items.discard(input())
print(sorted(items))


# Explanation
# discard removes the item when present and does nothing when it is absent.
