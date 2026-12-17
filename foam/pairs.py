"""Check no-L-pair translation, including all multiplicities, over the integers."""

from collections import Counter
from math import comb, factorial, prod
from transfer import samples


def moment(j):
    return 0 if j % 2 else factorial(j) // factorial(j // 2)


def test(d, n):
    nu = [0] + list(range(d - 1, 0, -1)) + [0]
    h = [3 * (nu[i] + nu[i + 1]) for i in range(d)]
    halfvar = sum(x * x for x in h)
    # Direct multinomial expansion of R(a+2th,b). Last index is t.
    one = (0,) * (2 * d)
    steps = Counter()
    for i in range(d):
        for k in range(4):
            a = list(one)
            a[i] = 3 - k
            a[-1] = k
            steps[tuple(a)] += comb(3, k) * (2 * h[i]) ** k
        for j in (i, i + 1):
            if nu[j]:
                for k in range(2):
                    a = list(one)
                    a[i] = 1 - k
                    a[-1] = k
                    v = 3 * (2 * h[i]) ** k
                    steps[tuple(a)] -= nu[j] * v
                    a[d + j - 1] = 1
                    steps[tuple(a)] += v
    v = {one: 1}
    row = list(samples(n, d))[-1]
    res = [0] * (n + 1)
    for k in range(n + 1):
        t = Counter()
        for a, u in v.items():
            w = u * prod(moment(q) for q in a[:d])
            if not w:
                continue
            for j, q in enumerate(a[d:-1], 1):
                w *= prod(nu[j] + 2 * b for b in range(q))
            t[a[-1]] += w
        assert min(t.values(), default=0) >= 0
        for p, w in t.items():
            if k + p <= n:
                res[k + p] += comb(k + p, k) * factorial(p) * w
        if k < n:
            new = Counter()
            for a, u in v.items():
                for b, w in steps.items():
                    if a[-1] + b[-1] <= n - k - 1:
                        new[tuple(x + y for x, y in zip(a, b))] += u * w
            v = new
    con = [0] * (n + 1)
    for k in range(n + 1):
        if k:
            con[k] = row[k] - sum(
                comb(k - 1, j - 1) * con[j] * row[k - j] for j in range(1, k)
            )
        no_pairs = sum(
            comb(k, 2 * j) * moment(2 * j) * (-halfvar) ** j * row[k - 2 * j]
            for j in range(k // 2 + 1)
        )
        assert no_pairs == res[k]
        if k > 2:
            assert 0 <= con[k] <= no_pairs <= row[k]
    print("d, r, connected, no L-pair, full", d, n, con[n], res[n], row[n])


if __name__ == "__main__":
    for args in [(1, 12), (2, 10), (3, 8), (4, 6)]:
        test(*args)
