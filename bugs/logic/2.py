def limit(arr, min_lim=None, max_lim=None):
    return list(filter(lambda x: (min_lim <= x <= max_lim), arr))
