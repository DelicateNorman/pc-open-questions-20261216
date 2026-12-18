"""Enumerate simultaneous deformations by moving grid sites; no edge formula for construction."""

from itertools import product
from collections import Counter, defaultdict
from verify import crossing


def probe(profile, shape):
    k = len(profile)
    rows, cols = shape
    ids = list(product(range(rows), range(cols)))
    adjacent = [
        (a, b)
        for a in ids
        for b in ids
        if a < b and sum(abs(i - j) for i, j in zip(a, b)) == 1
    ]
    pairs = 0
    expected = defaultdict(set)
    for options in product([-1, 1], repeat=len(adjacent)):
        assigned = {
            (i, j): (i // k, j // k) for i in range(rows * k) for j in range(cols * k)
        }
        for (a, b), sign in zip(adjacent, options):
            r, c = a
            for t, v in enumerate(profile):
                if not v:
                    continue
                new, old = (a, b) if v * sign == 1 else (b, a)
                offset = int(new == b)
                x = (
                    ((r + 1) * k - offset, c * k + t)
                    if a[0] != b[0]
                    else (r * k + t, (c + 1) * k - offset)
                )
                assert assigned[x] == old
                assigned[x] = new
        assert Counter(assigned.values()) == Counter({a: k * k for a in ids})
        cuts = defaultdict(set)
        for (i, j), a in assigned.items():
            for w in ((i + 1, j), (i, j + 1)):
                if (b := assigned.get(w, a)) != a:
                    cuts[tuple(sorted((a, b)))].add(((i, j), w))
        assert set(cuts) == set(adjacent)
        for e, sg in zip(adjacent, options):
            xx = cuts[e]
            if (e, sg) in expected:
                assert expected[e, sg] == xx
            expected[e, sg] = xx
            assert len(xx) == k + 4
        pairs += 1
    p = crossing(profile)
    q = crossing([-v for v in profile])
    h = profile.count(1)
    d = 4 * h + (8 if k == 2 * h + 5 else 4)
    assert len(p ^ q) == d
    for e in adjacent:
        assert len(expected[e, 1] ^ expected[e, -1]) == d
    print(shape, "side", k, "global configurations", pairs, "symmetric difference", d)


if __name__ == "__main__":
    for gap in (0, 1):
        for h, sh in ((1, (2, 3)), (3, (2, 2)), (2, (3, 2))):
            probe([0, 0] + [1] * h + [0] * gap + [-1] * h + [0, 0], sh)
