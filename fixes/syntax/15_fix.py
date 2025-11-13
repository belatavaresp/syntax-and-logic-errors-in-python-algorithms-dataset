"""
Iterative version of binary exponentiation

Calculate a ^ n
if mod is specified, return the result modulo mod

Code error introduced by AI, added missing colon in line 11 to fix the bug.
"""
def power(a: int, n: int, mod: int = None):
    ans = 1
    while n:
        if n & 1:
            ans = ans * a
        a = a * a
        if mod:
            ans %= mod
            a %= mod
        n >>= 1
    return ans
