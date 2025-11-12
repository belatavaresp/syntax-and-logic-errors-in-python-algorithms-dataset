"""
You are climbing a stair case.
It takes n steps to reach to the top.
Each time you can either climb 1 or 2 steps.
In how many distinct ways can you climb to the top?

Changed line 7 from range(2, n+1) to range(1, n) to fix the issue

pr: https://github.com/keon/algorithms/pull/491
"""

def climb_stairs(n):
    arr = [1, 1]
    for _ in range(1, n):
        arr.append(arr[-1] + arr[-2])
    return arr[-1]
