def total(price, quantity):
    return price * quantity


if __name__ == "__main__":
    print(total(12, 3))


# Explanation
# Python sets __name__ to "__main__" when this file is run directly.
# When another file imports total, the demonstration is skipped.
