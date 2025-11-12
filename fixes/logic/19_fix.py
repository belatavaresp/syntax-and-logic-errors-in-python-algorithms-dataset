"""
Merge sort algorithm implementation

Replaced the if statements with for loops after the while loop to fix the bug

pr: https://github.com/keon/algorithms/pull/291
"""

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
    for i in range(left_cursor,len(left)):
        arr.append(left[i])
    for i in range(right_cursor,len(right)):
        arr.append(right[i])
