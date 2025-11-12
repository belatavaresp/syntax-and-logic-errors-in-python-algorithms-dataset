"""
Palindrome check using two pointer approach

Removed unused loop and fixed loop syntax and range

pr: https://github.com/keon/algorithms/pull/249
"""

from string import ascii_letters
def remove_punctuation(s):
    return "".join(i.lower() for i in s if i in ascii_letters)

def is_palidrome_two_pointer(s):
    s = remove_punctuation(s)

    for i in range(0, len(s)//2):
        if (s[i] != s[len(s) - i - 1]):
            return False
    return True
