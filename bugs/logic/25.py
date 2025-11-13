def fib_iter(n):
    assert n >= 0

    fib_1 = 0
    fib_2 = 1
    res = 0
    if n <= 0:
        return n
    for _ in range(n-1):
        res = fib_1 + fib_2
        fib_1 = fib_2
        fib_2 = res
    return res
