"""Independent weighted completion count using strings of dependence markers."""

from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json


def push(w, i, sign):
    strands = list(w)
    cancel = strands[i].endswith("-" if sign == "+" else "+")
    for j in range(max(0, i - 1), min(len(w), i + 2)):
        old = strands[j]
        if cancel:
            assert j == i or old.endswith(".")
            strands[j] = old[:-1]
        else:
            strands[j] = old + (sign if j == i else ".")
    return tuple(strands)


def length(w):
    return sum(s.count("+") + s.count("-") for s in w)


def check(case):
    m = case["half"]
    weights = case["weights"]
    root = ("",) * len(weights)

    def follow(a):
        for i, c in enumerate(weights):
            for sign in "+-":
                yield push(a, i, sign), c

    # Number of ways to travel the remaining steps, by recursion on the
    # shortest path ball of radius m containing any such loop.
    counts = Counter({root: 1})
    forward = []
    for _ in range(m):
        forward.append(counts)
        nxt = Counter()
        for w, k in counts.items():
            for v, c in follow(w):
                nxt[v] += k * c
        counts = nxt
    forward.append(counts)
    second = 0
    for t in reversed(range(m + 1)):
        hist = Counter()
        for w, v in forward[t].items():
            hist[length(w)] += v * counts[w]
        assert sum(hist.values()) == case["partition"]
        assert case["cuts"][t] == [hist[i] for i in range(t + 1)]
        second += (1 if t == m else 2) * sum(i * i * c for i, c in hist.items())
        if t:
            counts = {
                v: sum(c * counts[w] for w, c in follow(v)) for v in forward[t - 1]
            }
    assert Q(second, 4 * m * counts[root]) == Q(*case["square"])
    return counts[root]


if __name__ == "__main__":
    for d in json.loads(Path(__file__).with_name("claims.json").read_text()):
        print(d["weights"], d["half"], check(d))
