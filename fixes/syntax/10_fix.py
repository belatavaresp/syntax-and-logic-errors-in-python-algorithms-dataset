"""
You are climbing a stair case.
It takes `steps` number of steps to reach to the top.

Each time you can either climb 1 or 2 steps.
In how many distinct ways can you climb to the top?

Note: Given argument `steps` will be a positive integer.

Code error introduced by AI, added missing comma in line 20 to fix the bug.
"""

def climb_stairs_optimized(steps):
    a_steps = b_steps = 1
    for _ in range(steps):
        a_steps, b_steps = b_steps, a_steps + b_steps
    return a_steps
