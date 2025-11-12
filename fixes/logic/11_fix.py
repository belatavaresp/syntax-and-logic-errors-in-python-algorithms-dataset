"""
The code finds the length of the longest substring without repeating characters,
Replaced the buggy approach that cleared the entire temporary array when encountering a duplicate
with a sliding window algorithm that uses a dictionary to track character positions and only moves
the window's start pointer forward when duplicates are found.

pr: https://github.com/keon/algorithms/pull/390
"""

def longest_non_repeat_v1(string):
    dict = {}
    max_length = 0
    j = 0
    for i in range(len(string)):
        if string[i] in dict:
            j = max(dict[string[i]], j)
        dict[string[i]] = i + 1
        max_length = max(max_length, i - j + 1)
    return max_length
