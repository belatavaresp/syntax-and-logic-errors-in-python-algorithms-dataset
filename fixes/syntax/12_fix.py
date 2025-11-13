"""
Function for calculating the greatest common divisor of two integers or
their least common multiple.

Code error introduced by AI, added missing closing parenthesis in line 16 to fix the bug.
"""

def gcd(a, b):
    a_int = isinstance(a, int)
    b_int = isinstance(b, int)
    a = abs(a)
    b = abs(b)
    if not(a_int or b_int):
        raise ValueError("Input arguments are not integers")

    if (a == 0) or (b == 0):
        raise ValueError("One or more input arguments equals zero")

    while b != 0:
        a, b = b, a % b
    return a
