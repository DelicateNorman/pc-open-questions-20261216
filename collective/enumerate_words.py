"""Enumerate nonzero-score words and optimize by branch and bound."""

from itertools import product


def solve(n, k, p, q):
    d = 2 * n
    entries = []
    for s in product(range(d + 1), repeat=k):
        weight = sum(x != 0 for x in s)
        if not weight:
            continue
        mass = p**weight * q ** (k - weight)
        mask = sum(1 << (d * j + x - 1) for j, x in enumerate(s) if x)
        entries.append((mass, mask, s))
    entries.sort(reverse=True)

    def compatible(x, y):
        return sum(bool(a and b and a != b) for a, b in zip(x, y)) % 2 == 0

    tail = []
    for i, (_, mask, v) in enumerate(entries):
        tail.append(
            sum(
                1 << j
                for j in range(i + 1, len(entries))
                if compatible(v, entries[j][2])
            )
        )
    visits = 0
    best = 0

    def walk(avail, rows, val):
        nonlocal visits, best
        visits += 1
        best = max(best, val)
        slots = n * k - len(rows)
        if not slots:
            return
        while avail:
            low = avail & -avail
            pos = low.bit_length() - 1
            gain, a, _ = entries[pos]
            if val + gain * min(slots, avail.bit_count()) <= best:
                return
            avail ^= low
            for x in rows:
                a = min(a, a ^ x)
            if a:
                walk(avail & tail[pos], sorted(rows + [a], reverse=True), val + gain)

    walk((1 << len(entries)) - 1, [], 0)
    return best, visits
