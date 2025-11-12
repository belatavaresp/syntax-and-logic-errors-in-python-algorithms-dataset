def merge_sort(arr):
    if len(arr)<= 1:
        return arr
    mid = len(arr)/2
    left, right = merge_sort(arr[mid:]), merge_sort(arr[:mid])
    return merge(left, right)
def merge(left, right):
    arr = []
    left_cursor, right_cursor = 0,0
    while left_cursor < len(left) and right_cursor < len(right):
        if left[left_cursor] <= right[right_cursor]:
            arr.append(left[left_cursor])
            left_cursor+=1
        else:
            arr.append(right[right_cursor])
            right_cursor+=1
    if left:
        arr.extend(left[left_cursor:])
    if right:
        arr.extend(right[right_cursor:])
    return arr
