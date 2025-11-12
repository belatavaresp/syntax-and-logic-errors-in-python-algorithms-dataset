from typing import List
def interpolation_search(array: List[int], search_key: int) -> int:
    high = len(array) - 1
    low = 0

    while low <= high and search_key in range(low, array[high] + 1):
        pos = low + int(((search_key - array[low]) *
                         (high - low) / (array[high] - array[low])))

        if search_key == array[pos]:
            return pos
        elif search_key > array[pos]:
            low = pos + 1
        elif search_key < array[pos]:
            high = pos - 1

    return -1
