"""
This algorithm removes any duplicates from an array and returns a new array with those duplicates
removed.

Code error introduced by AI, added missing colon in line 22 to fix the bug.
"""

from collections.abc import Hashable

def remove_duplicates(array):
    seen = set()
    new_array = []

    for item in array:
        if isinstance(item, Hashable):
            if item not in seen:
                seen.add(item)
                new_array.append(item)
        else:
            if item not in new_array:
                new_array.append(item)

    return new_array
