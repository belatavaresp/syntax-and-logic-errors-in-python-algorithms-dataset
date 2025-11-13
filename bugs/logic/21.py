def binary_search(array, query):
    low, high = 0, len(array) - 1
    while low < high:
        mid = (high + low) // 2
        val = array[mid]
        if val == query:
            return mid

        if val < query:
            low = mid + 1
        else:
            high = mid - 1
    return None
