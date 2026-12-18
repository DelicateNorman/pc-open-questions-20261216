"""Exact word weights on the Cayley graph, with an endpoint feasibility cutoff."""

from collections import defaultdict
from fractions import Fraction as Q


def append(w, x):
    # Cross only a commuting suffix. Delete if it exposes the inverse.
    i = len(w)
    while i and abs(abs(w[i - 1]) - abs(x)) >= 2:
        i -= 1
    if i and w[i - 1] == -x:
        return w[: i - 1] + w[i:]
    # The first blocked letter is required to precede x. Insert at the
    # earliest subsequent slot at which x beats the next available letter.
    while i < len(w) and w[i] < x:
        i += 1
    return w[:i] + (x,) + w[i:]


def bridge(weights, m):
    alphabet = [(sign * (i + 1), a) for i, a in enumerate(weights) for sign in [1, -1]]
    rows = [{(): 1}]
    total = 2 * m
    hist = [None] * (m + 1)
    for t in range(1, total + 1):
        step = defaultdict(int)
        for w, c in rows[-1].items():
            for x, a in alphabet:
                v = append(w, x)
                if len(v) <= total - t:
                    step[v] += c * a
        rows.append(dict(step))
        if t >= m:
            k = total - t
            h = [0] * (k + 1)
            for v, b in step.items():
                h[len(v)] += b * rows[k].get(v, 0)
            hist[k] = h
        if t > m:
            rows[t - 1] = None
    partition = hist[0][0]
    if not partition or any(sum(row) != partition for row in hist):
        raise ArithmeticError("inconsistent cut weights")
    numerator = sum(
        (1 if k == m else 2) * sum(i * i * v for i, v in enumerate(row))
        for k, row in enumerate(hist)
    )
    return partition, hist, Q(numerator, 2 * total * partition)
