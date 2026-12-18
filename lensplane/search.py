"""Optional discovery only. Output can vary across platforms. Check with verify.py."""

from verify import center, evaluation, proof, grid, chart, order
from project import Z
import json
from functools import lru_cache
import numpy as np


def find(P):
    @lru_cache(None)
    def roots(x, y, n, m):
        if n > 0 and x % 2 == 0:
            return roots(x // 2, y, n - 1, m)
        if m > 0 and y % 2 == 0:
            return roots(x, y // 2, n, m - 1)
        p = center(P, x, y, 2**n, 2**m)
        a = p(Z([5, 1])).coeffs()
        scale = max(map(abs, a))
        return 5 + np.roots([int(i) / int(scale) for i in reversed(a)])

    def pick(box, accurate=False):
        x, y, n, m = box

        def get(i, j):
            if not accurate:
                return roots(2 * x + i, 2 * y + j, n + 1, m + 1)
            f = center(P, 2 * x + i, 2 * y + j, 2 ** (n + 1), 2 ** (m + 1))
            return (
                np.array(
                    [
                        complex(v)
                        for v, a in f(Z([5, 1])).complex_roots()
                        for _ in range(a)
                    ]
                )
                + 5
            )

        mids = get(1, 1)
        opts = []
        centers = []
        for v in mids:
            if v.imag < 1e-5:
                continue
            g = sum(1 / (v - t) for t in mids if t != v)
            for factor in [0.32, 0.60, 0.92]:
                delta = min(0.6 * v.imag, factor / max(abs(g), 1e-12))
                opts.append(v - 1j * delta)
                centers.append(delta)
        if not opts:
            return [], n <= m
        zs = np.asarray(opts)

        def scores(group):
            return (1 / (zs[:, None] - group[None, :])).imag.sum(axis=1) * np.array(
                centers
            ) ** 1.5

        s = scores(mids)
        r = np.minimum(scores(get(0, 1)), scores(get(2, 1)))
        v = np.minimum(scores(get(1, 0)), scores(get(1, 2)))
        result = np.minimum(np.minimum(s, r), v)
        if np.max(result) > 0:
            for i, j in ((0, 0), (0, 2), (2, 0), (2, 2)):
                result = np.minimum(result, scores(get(i, j)))
        cand = [
            (round(zs[i].real * 100000), round(zs[i].imag * 100000), 100000)
            for i in np.argsort(-result)
            if result[i] > 1.0e-6
        ]
        # Choose the direction that causes problems along the center cross.
        straight = np.max(np.minimum(v, s)) > np.max(np.minimum(r, s))
        return cand, straight

    return pick


def halves(box, axis):
    x, y, n, m = box
    if axis:
        return [(2 * x + i, y, n + 1, m) for i in range(2)]
    return [(x, 2 * y + i, n, m + 1) for i in range(2)]


def discover(P):
    pick = find(P)
    pairs = []
    import time

    start = time.time()

    def step(box):
        cand, horiz = pick(box)
        x, y, n, m = box
        if n + m > 15 and not cand:
            cand, horiz = pick(box, True)
        for z in cand[:2]:
            if proof(evaluation(P, z), box):
                pairs.append([box, z])
                if len(pairs) % 100 == 0:
                    print(len(pairs), box, round(time.time() - start), flush=True)
                return
        if max(n, m) >= 15:
            print("failed", box, "estimate", cand[:2], flush=True)
            raise ValueError
        if n - m >= 5:
            horiz = False
        if m > n + 1:
            horiz = True
        for b in halves(box, horiz):
            step(b)

    step((0, 0, 0, 0))
    print("done", len(pairs), round(time.time() - start), flush=True)
    return pairs


if __name__ == "__main__":
    import sys

    P = grid()
    results = [discover(chart(P, sign, swap)) for sign, swap in order]
    with open(sys.argv[1], "x") as f:
        json.dump(results, f)
