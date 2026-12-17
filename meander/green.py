"""Exact joint counts from connected components of the two green forests."""

import sys
from collections import Counter


def step(state, mask, r):
    a, b, colors, done = state
    stacks = [list(a), list(b)]
    flags = list(colors)
    idx = len(flags)
    flags.append(0)  # Bits for top-left, bottom-left, top-right, bottom-right.
    for i, s in enumerate(stacks):
        if mask >> i & 1:
            if s:
                u = s.pop()
                if u != idx:
                    flags[idx] |= flags[u]
                    for w in stacks:
                        for j, t in enumerate(w):
                            if t == u:
                                w[j] = idx
            else:
                flags[idx] |= 1 << i
    for i, s in enumerate(stacks):
        if mask >> (i + 2) & 1:
            s.append(idx)
    # A pending up deeper than r cannot be removed by the r future arrivals.
    for side, s in enumerate(stacks):
        while len(s) > r:
            flags[s.pop(0)] |= 4 << side
    for f in flags:
        if f & 9 == 9:
            done |= 1
        if f & 6 == 6:
            done |= 2
    order = dict.fromkeys(stacks[0] + stacks[1])
    relabel = {v: i for i, v in enumerate(order)}
    return (
        tuple(map(relabel.get, stacks[0])),
        tuple(map(relabel.get, stacks[1])),
        tuple(flags[t] for t in order),
        done,
    )


def count(n):
    state = ((), (), (), 0)
    cur = Counter(step(state, i * 4 + 3, n - 1) for i in range(4))
    high = 1
    for r in range(n - 2, -1, -1):
        nxt = Counter()
        for h, v in cur.items():
            for i in range(16):
                nxt[step(h, i, r)] += v
        cur = nxt
        high = max(high, len(cur))
    assert sum(cur.values()) == 2 ** (4 * n - 2)
    return high, [cur[((), (), (), i)] for i in range(4)]


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("usage: green.py [size]")
    sizes = range(1, 11) if len(sys.argv) == 1 else [int(sys.argv[1])]
    for n in sizes:
        if n < 1:
            sys.exit("size must be positive")
        high, row = count(n)
        if row[0] != row[3] or row[1] != row[2] or sum(row) != 1 << (4 * n - 2):
            sys.exit("symmetry or total failed")
        verdict = "VIOLATION" if 4 * row[3] > sum(row) else "within bound"
        print(n, row[3], sum(row), high, verdict, flush=True)
