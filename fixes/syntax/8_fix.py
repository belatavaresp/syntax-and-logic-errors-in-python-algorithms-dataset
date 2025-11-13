"""
Iterative string reversal implementation
Code error introduced by AI, fixed indentation in line 12 to fix the bug.
"""

def iterative(s):
    r = list(s)
    i, j = 0, len(s) - 1
    while i < j:
        r[i], r[j] = r[j], r[i]
        i += 1
        j -= 1
    return "".join(r)
