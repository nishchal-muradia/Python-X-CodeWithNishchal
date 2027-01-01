# Q4. Checkout Copy Count
# Question
# Write a program with a LibraryBook class holding a nonnegative available copy count. A
# checkout() method should subtract one and return True when a copy exists, or return
# False and leave the count at zero. Read the initial count and the number of attempts.
# Print the result of each attempt and the final count.
# Sample input
# 1 2
# Sample output
# True
# False
# Remaining: 0

class LibraryBook:
    def __init__(self, available):
        self.available = available

    def checkout(self):
        if self.available == 0:
            return False
        self.available -= 1
        return True


available, attempts = map(int, input().split())
book = LibraryBook(available)
for attempt in range(attempts):
    print(book.checkout())
print("Remaining:", book.available)


# Explanation
# A checkout returns False at zero. Otherwise it subtracts one copy and returns True.
