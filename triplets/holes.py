"""Count 12-edge partial matchings independently; keep the exact uncovered triple."""

from collections import Counter
import json
from pathlib import Path


def holes(H):
    m = len(H[0])
    E = {tuple(e) for M in H for e in M}
    cover = [[set() for _ in range(m)] for _ in range(3)]
    for e in E:
        for j in range(3):
            cover[j][e[j]].add(e)
    full = set(range(m))
    counts = Counter()

    # Branch on the least flexible still-required row. The other two
    # parts may each leave one uncovered; choose which only at the leaf.
    def search(rows, avail, B, C, skip):
        if not rows:
            counts[skip, next(iter(B)), next(iter(C))] += 1
            return
        a = min(rows, key=lambda k: len(avail & cover[0][k]))
        for _, b, c in avail & cover[0][a]:
            search(
                rows - {a}, avail - cover[1][b] - cover[2][c], B - {b}, C - {c}, skip
            )

    for skip in range(m):
        search(full - {skip}, E, full, full, skip)
    visible = {
        e
        for e in counts
        if any(cover[i][e[i]] & cover[j][e[j]] for i, j in [(0, 1), (1, 2), (2, 0)])
    }
    assert visible == E and all(counts[e] == 1 for e in E)
    return counts


if __name__ == "__main__":
    H = json.loads(Path(__file__).with_name("six.json").read_text())["labels"]
    assert H == [
        [[i, (2 * i + s) % 13, (-3 * i - s) % 13] for i in range(13)]
        for s in (0, 1, 2, 4, 5, 8)
    ]
    v = holes(H)
    assert all(sum(e) % 13 == 0 for e in v)
    print(
        sum(v.values()),
        "near matchings;",
        len(v),
        "different holes;",
        sum(u == 1 for u in v.values()),
        "hole triples from exactly one partial matching",
    )
