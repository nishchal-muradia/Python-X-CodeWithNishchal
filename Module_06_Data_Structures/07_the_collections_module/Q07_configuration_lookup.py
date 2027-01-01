# Q7. Configuration Lookup
# Question
# Write a program using ChainMap over the given overrides and defaults, with overrides
# first. Read a setting name and print its effective value or Unknown if neither mapping
# defines it.
# Sample input
# Defaults: theme=light, language=en. Overrides: theme=dark. Query: theme
# Sample output
# dark

from collections import ChainMap

defaults = {"theme": "light", "language": "en"}
overrides = {"theme": "dark"}
settings = ChainMap(overrides, defaults)
name = input()
print(settings.get(name, "Unknown"))


# Explanation
# ChainMap searches the overrides first and uses the defaults for keys absent from the
# overrides.
