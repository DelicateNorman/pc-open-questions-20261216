"""Count boxes with no opposite-corner black path by scanning black points."""

from collections import Counter


def mates(z):
    pairs = [None] * len(z)
    t = []
    for i, c in enumerate(z):
        if c == "(":
            t.append(i)
        if c == ")":
            j = t.pop()
            pairs[i] = j
            pairs[j] = i
    assert not t
    return pairs


def join(c, u, v):
    if c[u] in "()" or c[v] in "()":
        m = mates(c)
        a, b = m[u], m[v]
        if a == v:
            pass
        elif a is None:
            c[b] = c[u]
        elif b is None:
            c[a] = c[v]
        else:
            c[min(a, b)] = "("
            c[max(a, b)] = ")"
    elif c[u] + c[v] in ("Tb", "bT", "Bt", "tB"):
        return False
    return True


def contact(c, i, label):
    # Finalize a right-boundary terminal that is already too deep to pop.
    if c[i] in "()":
        c[mates(c)[i]] = label
    elif c[i] + label in ("Tb", "Bt"):
        return False
    return True


def cap(a, b, r):
    while len(a) > r:
        c = list(a + b)
        if not contact(c, 0, "t"):
            return
        a, b = "".join(c[1 : len(a)]), "".join(c[len(a) :])
    while len(b) > r:
        c = list(a + b)
        if not contact(c, -1, "b"):
            return
        a, b = "".join(c[: len(a)]), "".join(c[len(a) : -1])
    return a + "|" + b


def update(z, r):
    # Both push, only upper pushes, only lower pushes, or both close.
    a, b = z.split("|")
    yield cap(a + "(", ")" + b, r)
    yield cap(a + (b[0] if b else "B"), b[1:], r)
    yield cap(a[:-1], (a[-1] if a else "T") + b, r)
    if not a:
        a = "T"
    if not b:
        b = "B"
    h = len(a)
    c = list(a + b)
    if join(c, h - 1, h):
        yield cap("".join(c[: h - 1]), "".join(c[h + 1 :]), r)


def count(n):
    D = {"|": 1}
    peak = 1
    for r in range(2 * n - 2, -1, -1):
        T = Counter()
        for z, v in D.items():
            for h in update(z, r):
                if h is not None:
                    T[h] += v
        D = T
        peak = max(peak, len(D))
    assert list(D) == ["|"]
    assert D["|"] % 2 == 0
    return D["|"] // 2, peak


if __name__ == "__main__":
    for n in range(1, 11):
        j, peak = count(n)
        print(n, j, peak, flush=True)
