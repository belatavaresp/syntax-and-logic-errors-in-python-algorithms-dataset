"""
Get factors of a number implementation

Fixed syntax error from combis += combi + [i, n/i], to combis.append(combi + [i, n/i]), in line 16
and from todo += (n/i, i, combi+[i]), to todo.append( [n / i, i, combi+[i] ] ) in line 17

pr: https://github.com/keon/algorithms/pull/126
"""

def getFactors(self, n):
    todo, combis = [(n, 2, [])], []
    while todo:
        n, i, combi = todo.pop()
        while i * i <= n:
            if n % i == 0:
                combis.append(combi + [i, n/i]),
                todo.append( [n / i, i, combi+[i] ] )
            i += 1
    return combis
