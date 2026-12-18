"""Check hyperplane identities by restricting matrices, not assumed spread incidence."""

from random import Random
from itertools import combinations
from pathlib import Path
import json
from verify import encode, rank, verify
from catalog import kernel


def tests(n, terms, all_planes):
    base = encode(n, terms)
    A = [[0] * n]
    for b in base:
        A.extend([[x ^ y for x, y in zip(b, z)] for z in A])
    d = {x: ((1 << (n - 2 - rank(A[x]))) - 1) // 3 for x in range(1, 1 << n)}
    D = sum(d.values())
    bad = {x for x, v in d.items() if v}
    if n >= 8:
        assert len(bad) % 2 and len(bad) >= 7
        if n % 6 == 4:
            assert D >= 15
    for y in range(1, (1 << n) if all_planes else 5):
        p = y.bit_length() - 1
        keep = [i for i in range(n) if i != p]
        H = [x for x in d if (x & y).bit_count() % 2 == 0]
        dh = sum(d[x] for x in H)
        if n >= 8:
            assert dh % 4 == D % 4
        old = 0
        new = 0
        for x in H:
            rad = kernel(A[x])
            old += sum(1 for z in rad if z != x and (z & y).bit_count() % 2 == 0)
            sub = []
            for i in keep:
                a = A[x][i] ^ (A[x][p] if y >> i & 1 else 0)
                sub.append(a ^ (y if a >> p & 1 else 0))
            new += ((1 << (n - 2 - rank(sub))) - 1) // 3
        assert old == 6 * (((1 << n) - 4) // 12 + 3 * dh - D)
        assert new == (1 << (n - 2)) - 1 + 7 * dh - 3 * D
    return y


if __name__ == "__main__":
    cases = json.loads(Path(__file__).with_name("forms.json").read_text())
    rng = Random(102)
    failures = checks = 0
    for c in cases:
        checks += tests(c["n"], c["triples"], c["n"] <= 8)
        for patch in (
            {"rank": c["rank"] + 1},
            {"rank": True},
            {"n": 7},
            {"nullities": []},
            {"triples": c["triples"] * 2},
            {"triples": [[1, 1, 2]]},
            {"triples": [[0, 2, c["n"]]]},
            {"triples": []},
            {"extra": 3},
        ):
            try:
                verify(c | patch)
            except ValueError:
                failures += 1
            else:
                raise AssertionError(patch)
    for n in (8, 10, 12):
        for active in (0, 3, n - 2, n, n):
            terms = [a for a in combinations(range(active), 3) if rng.randrange(2)]
            checks += tests(n, terms, False)
    print("hyperplanes", checks, "invalid examples rejected", failures)
