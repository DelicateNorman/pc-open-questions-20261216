"""Exact checks for finite prefixes of example.md. Standard library only."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter


def demand(ok, reason):
    if not ok:
        raise ValueError(reason)


def data(n):
    x = [F(0)] + [F(1, 4**i) for i in range(1, n+1)]
    u = [F(1)] + [F(1, 32*2**i) for i in range(1, n+1)]
    d = [F(0)] + [F(1, 1024*16**i) for i in range(1, n+1)]
    diag = {v: (u[i]**2, d[i] if i else sum(d)) for i, v in enumerate(x)}
    off = {}
    for i, j in combinations(range(n+1), 2):
        m = (x[i]+x[j])/2
        demand(m not in diag, "label collision")
        pair = (u[i]*u[j], d[j] if i == 0 else F(0))
        off[x[i], x[j]] = pair
        diag[m] = tuple(2*q for q in pair)
    return diag, off


def check(n, diag, off):
    # This checks the specified construction, not generic operator positivity.
    for (x, y), pair in off.items():
        m = (x+y)/2
        demand(m in diag and all(d >= 2*abs(c) for d,c in zip(diag[m], pair)),
               "midpoint envelope")
    demand((diag, off) == data(n), "not the prescribed Gram construction")
    z = sum(map(sum, diag.values()))
    demand(z == (1+(1-F(1,2**n))/32)**2 + (1-F(1,16**n))/3840, "trace")
    w = {x: sum(d)/z for x,d in diag.items()}
    freq = set()
    for x,y in combinations(diag, 2):
        for a,b in ((x,y),(y,x)):
            h = (a-b, a*a-b*b)
            demand(h not in freq, "ordered frequency collision")
            freq.add(h)
    # Enumerate both possible parents of each half edge via all occupied midpoints.
    charged = Counter()
    for x,y in combinations(diag, 2):
        m = (x+y)/2
        if m in diag:
            for a,b in ((x,m),(m,y)):
                demand(2*abs(b-a) == abs(y-x), "length")
                charged[tuple(sorted((a,b)))] += 1
    demand(max(charged.values()) <= 2, "line count")
    inverse = sum(w[x]*w[y]/abs(x-y) for x,y in off if x == 0)
    residual = sum(2*d*d/(3*z*z*(x-y)**2) for (x,y),(_,d) in off.items())
    demand(inverse >= n/(1024*z*z), "divergent lower bound")
    demand(residual*z*z == F(2,45*1024**2)*(1-F(1,16**n)), "residual")
    return len(diag), len(freq), max(charged.values())

if __name__ == "__main__":
    for n in (1, 4, 8, 12):
        print("depth, labels, frequencies, max charge count:", n, *check(n,*data(n)))
    z = F(33,32)**2+F(4,15*1024)
    residual = F(2,45*1024**2)/z**2
    demand(z == F(16339,15360) and residual == F(10,266962921), "limits")
    print("limiting trace, ordered residual:", z, residual)
    for mutation in ("missing", "short", "coherence", "diagonal"):
        diag, off = data(4)
        m = F(1,8)
        if mutation == "missing":
            del diag[m]
        elif mutation == "short":
            diag[m] = (diag[m][0], diag[m][1]/2)
        elif mutation == "coherence":
            off[0,F(1,4)] = (F(1,32), F(1,16384))
        else:
            diag[0] = (F(0),F(0))
        try:
            check(4,diag,off)
        except ValueError as err:
            print("rejected", mutation, err)
        else:
            raise AssertionError("negative control accepted")
