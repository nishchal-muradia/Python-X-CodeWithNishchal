# Q6. Recent Pages
# Question
# Write a program using an OrderedDict. Read space-separated page names. For each page,
# add it if new or move it to the end if already present. After all visits, print page
# names from least recently visited to most recently visited.
# Sample input
# home docs help docs home
# Sample output
# ['help', 'docs', 'home']

from collections import OrderedDict

visits = input().split()
pages = OrderedDict()
for page in visits:
    if page in pages:
        pages.move_to_end(page)
    else:
        pages[page] = None
print(list(pages))


# Explanation
# Put new pages at the end, and move repeated pages there on every visit.
