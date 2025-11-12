"""
Given a non-negative number represented as an array of digits,
adding one to each numeral.

Changed idx to idx[0] to fix the issue

pr: https://github.com/keon/algorithms/pull/432
"""
def plus_one(num_arr):
    for idx in reversed(list(enumerate(num_arr))):
        num_arr[idx[0]] = (num_arr[idx[0]] + 1) % 10
        if num_arr[idx[0]]:
            return num_arr
    return [1] + num_arr
