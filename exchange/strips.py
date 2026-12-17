"""Exhaustive deletion test. Row indices start at zero."""

from itertools import combinations
from collections import Counter
from functools import cache
from verify import dom, remove


def parts(n, m=None):
    if n == 0:
        yield ()
        return
    for k in range(min(m or n, n), 0, -1):
        for rest in parts(n - k, k):
            yield (k,) + rest


@cache
def tr(a):
    return tuple(sum(row >= i for row in a) for i in range(1, a[0] + 1)) if a else ()


@cache
def cost(a):
    return sum(a) * (sum(a) - 1) // 2 - sum(
        w * (w - 1 - 2 * i) // 2 for i, w in enumerate(a)
    )


@cache
def hs(t):
    # Mark the rightmost elements of each constant-height run independently.
    v = tr(t)
    out = []
    for k in range(1, len(v) + 1):
        for idx in combinations(range(len(v)), k):
            if any(
                i + 1 < len(v) and v[i + 1] == v[i] and i + 1 not in idx for i in idx
            ):
                continue
            cols = tuple(b - (i in idx) for i, b in enumerate(v))
            out.append((idx, tr(tuple(x for x in cols if x))))
    return out


def lift(a, idx):
    v = tr(a)
    sizes = Counter(v)
    marks = Counter(v[j] for j in idx)
    col = []
    for s, num in sizes.items():
        col.extend([s] * (num - marks[s]) + [s - 1] * marks[s])
    return tr(tuple(x for x in col if x))


def step(a, b, s):
    i = max(z for z in range(s + 1) if sum(a[:z]) == sum(b[:z]))
    r = max(z for z in range(len(a)) if a[z] == a[i])
    return next((u, j) for u, j, _ in remove(a) if j == r)


def run(limit):
    checks = Counter()
    worst = 0
    for n in range(3, limit + 1):
        for b in parts(n):
            for a in parts(n):
                if not dom(a, b):
                    continue
                checks["pairs"] += 1
                for idx, y in hs(b):
                    x = lift(a, idx)
                    assert dom(x, y) and sum(x) == sum(y)
                    assert 2 * (cost(a) - cost(x)) <= 3 * (cost(b) - cost(y))
                    checks["horizontal"] += 1
                for q, s, _ in remove(b):
                    p, r = step(a, b, s)
                    assert dom(p, q)
                    for y, h, _ in remove(q):
                        if h >= s:
                            continue
                        x, l = step(p, q, h)
                        assert dom(x, y)
                        u = cost(a) - cost(x) - 2 * (l != r)
                        v = cost(b) - cost(y) - 2
                        assert 0 <= 2 * u <= 3 * v
                        checks["collapse" if l == r else "vertical"] += 1
                        worst = max(worst, u / v)
    print("through", limit, checks, "worst vertical loss observed", worst)


if __name__ == "__main__":
    run(13)
