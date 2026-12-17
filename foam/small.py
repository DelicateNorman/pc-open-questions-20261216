"""Independent boundary recursion and literal endpoint gluing checks."""

from collections import Counter
from functools import cache
from math import comb, factorial
from transfer import samples, interpolate


@cache
def boundary(state):
    if not state:
        return (1,)
    k, *rest = state
    if k == 0:
        return (0,) + boundary(tuple(rest))
    nxt = Counter()
    if k >= 2:
        nxt[tuple(sorted([k - 2] + rest))] += k - 1
        for l in range(k - 1):
            nxt[tuple(sorted([l, k - 2 - l] + rest))] += 1
    for b, count in Counter(rest).items():
        child = rest.copy()
        child.remove(b)
        nxt[tuple(sorted(child + [k + b - 2]))] += 2 * b * count
    a = Counter()
    for key, w in nxt.items():
        for f, num in enumerate(boundary(key)):
            a[f] += w * num
    return tuple(a[i] for i in range(max(a) + 1))


def direct(n):
    # Edge i begins at corner i. Follow equivalences with undoable union-find.
    end = [3 * (i // 3) + (i + 1) % 3 for i in range(3 * n)]
    par = list(range(3 * n))
    hist = Counter()

    def root(i):
        while par[i] != i:
            i = par[i]
        return i

    def visit(sides, k):
        if not sides:
            hist[k] += 1
            return
        i = sides[0]
        for j in sides[1:]:
            tail = tuple(v for v in sides[1:] if v != j)
            for x, y in ((j, end[j]), (end[j], j)):
                changes = []
                for s, t in ((i, x), (end[i], y)):
                    a, b = root(s), root(t)
                    if a != b:
                        par[a] = b
                        changes.append(a)
                visit(tail, k - len(changes))
                for a in reversed(changes):
                    par[a] = a

    visit(tuple(range(3 * n)), 3 * n)
    return tuple(hist[k] for k in range(max(hist) + 1))


if __name__ == "__main__":
    tab = list(samples(26, 39))
    con = {}
    for n in range(2, 27, 2):
        deg = 3 * n // 2
        m = boundary((3,) * n)
        assert sum(m) == factorial(3 * n) // factorial(deg)
        assert m == interpolate([0] + [row[n] for row in tab[:deg]])
        if n <= 4:
            assert direct(n) == m
            print(n, m)
        # Remove proper components containing label 1.
        c = list(m)
        for r, v in con.items():
            for u, a in enumerate(v):
                for w, b in enumerate(boundary((3,) * (n - r))):
                    c[u + w] -= comb(n - 1, r - 1) * a * b
        assert min(c) == 0 and c[n // 2 + 2] > 0 and not any(c[n // 2 + 3 :])
        con[n] = c[: n // 2 + 3]
    print("matched all even sizes through", n, "and checked connected degrees")
    print("connected r=4", con[4], "r=6", con[6])
