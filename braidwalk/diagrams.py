"""Direct enumeration of every trivial eight-letter word on four generators."""

import json
from functools import cache
from pathlib import Path
from math import prod
from fractions import Fraction as Q


def pairs(items):
    if not items:
        yield []
        return
    for j in range(1, len(items)):
        for tail in pairs(items[1:j] + items[j + 1 :]):
            yield [(items[0], items[j])] + tail


def words(matching, word, filled):
    if filled == len(matching):
        yield tuple(word)
        return
    u, v = matching[filled]
    for i in (-4, -3, -2, -1, 1, 2, 3, 4):
        if any(
            u < b < v and abs(abs(word[a]) - abs(i)) < 2 for a, b in matching[:filled]
        ):
            continue
        word[u], word[v] = i, -i
        yield from words(matching, word, filled + 1)


@cache
def shortest(w):
    # Explore the entire swap and adjacent cancellation graph of the short word.
    frontier = [w]
    seen = set(frontier)
    while frontier:
        q = frontier.pop()
        for k in range(len(q) - 1):
            a, b = q[k : k + 2]
            if a == -b:
                s = q[:k] + q[k + 2 :]
            elif abs(abs(a) - abs(b)) >= 2:
                s = q[:k] + (b, a) + q[k + 2 :]
            else:
                continue
            if s not in seen:
                seen.add(s)
                frontier.append(s)
    return min(map(len, seen))


if __name__ == "__main__":
    found = set()
    num = 0
    for p in pairs(list(range(8))):
        for w in words(p, [0] * 8, 0):
            num += 1
            found.add(w)
    print(num, "decorated matchings,", len(found), "different words")
    assert num > len(found)
    cases = json.loads(Path(__file__).with_name("claims.json").read_text())[:2]
    results = [[[0] * (k + 1) for k in range(5)] for _ in cases]
    total = [0, 0]
    for w in found:
        a, b, c, d = (shortest(w[:k]) for k in range(1, 5))
        for j, case in enumerate(cases):
            wt = prod(case["weights"][abs(i) - 1] for i in w)
            for k, r in enumerate([0, a, b, c, d]):
                results[j][k][r] += wt
            total[j] += wt * (2 * (a * a + b * b + c * c) + d * d)
    for j, case in enumerate(cases):
        assert results[j] == case["cuts"]
        assert results[j][0][0] == case["partition"]
        z = Q(total[j], 16 * case["partition"])
        assert z == Q(*case["square"])
        print(case["weights"], z)
