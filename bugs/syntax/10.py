def climb_stairs_optimized(steps):
    a_steps = b_steps = 1
    for _ in range(steps):
        a_steps, b_steps = b_steps a_steps + b_steps
    return a_steps
