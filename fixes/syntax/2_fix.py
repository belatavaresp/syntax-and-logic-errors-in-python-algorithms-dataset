"""
Returns a list with the permutations.
Changes line 7 from elements to [elements]

pr: https://github.com/keon/algorithms/pull/487
"""
def permute(elements):
    if len(elements) <= 1:
        return [elements]
    else:
        tmp = []
        for perm in permute(elements[1:]):
            for i in range(len(elements)):
                tmp.append(perm[:i] + elements[0:1] + perm[i:])
        return tmp
