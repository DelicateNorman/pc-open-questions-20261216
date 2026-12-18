"""Verify an external catalog of binary 9-space representatives. Reads data only."""

import hashlib
import re
from itertools import permutations, combinations
from pathlib import Path
from collections import Counter, defaultdict
import sys
from burnside import count

SHA = "e9faf900043a025d486be6a51cde545f1a75477f4216269a702603dce36a4b79"


def rows(path):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA:
        raise ValueError("wrong catalog file")
    block = data.decode().split(" M9_REPS = {{")[1].split("}};")[0]
    forms = [
        int(a, 16) + (int(b, 16) << 64)
        for a, b in re.findall(r"\{(0x[\da-f]+)ULL, (0x[\da-f]+)ULL", block)
    ]
    assert len(forms) == 348 and all(0 < x < 1 << 120 for x in forms)
    return forms


def contractions(z):
    rows = [[0] * 10 for _ in range(10)]
    for index, triple in enumerate(combinations(range(10), 3)):
        if z >> index & 1:
            for i, j, k in permutations(triple):
                rows[i][j] ^= 1 << k
    all_rows = [(0,) * 10]
    for row in rows:
        all_rows.extend([tuple(i ^ j for i, j in zip(row, s)) for s in all_rows])
    # Restrict to a coordinate complement of one radical direction.
    u = next(i for i in range(1, 1024) if not any(all_rows[i]))
    d = u.bit_length() - 1

    def drop(x):
        return (x & ((1 << d) - 1)) | ((x >> (d + 1)) << d)

    return [
        tuple(drop(y) for j, y in enumerate(v) if j != d)
        for x, v in enumerate(all_rows)
        if not (x >> d & 1)
    ]


def rank(rows):
    piv = {}
    for x in rows:
        while x:
            j = x.bit_length()
            if j not in piv:
                piv[j] = x
                break
            x ^= piv[j]
    return len(piv)


def coarse(ranks):
    # exact multiset of Fourier coefficients of a rank-dependent function
    A = [1 << (4 * x) for x in ranks]
    k = 1
    while k < len(A):
        for base in range(0, len(A), 2 * k):
            for i in range(base, base + k):
                A[i], A[i + k] = A[i] + A[i + k], A[i] - A[i + k]
        k *= 2
    return tuple(sorted(A))


def kernel(rows):
    # incremental elimination keeps track of input combinations
    piv = {}
    null = [0]
    for i, y in enumerate(rows):
        tag = 1 << i
        while y:
            j = y.bit_length()
            if j not in piv:
                piv[j] = (y, tag)
                break
            a, b = piv[j]
            y ^= a
            tag ^= b
        if not y:
            null.extend([x ^ tag for x in null])
    return null[1:]


def fine(B):
    null = [kernel(x) for x in B]
    labels = [rank(x) for x in B]
    ans = []
    for _ in range(4):
        tags = [(0, ())] + [
            (labels[i], tuple(sorted((labels[j], labels[i ^ j]) for j in null[i])))
            for i in range(1, 512)
        ]
        codes = {v: i for i, v in enumerate(sorted(set(tags)))}
        ans.append(tuple(sorted(Counter(tags).items())))
        labels = [codes[v] for v in tags]
    return tuple(ans)


def screen(path):
    forms = rows(path)
    assert count(9) == len(forms) + 1
    classes = defaultdict(list)
    hits = []
    for index, z in enumerate(forms, 1):
        matrices = contractions(z)
        ranks = [rank(m) for m in matrices]
        classes[coarse(ranks)].append(z)
        if Counter(ranks) == {0: 1, 6: 231, 8: 280}:
            hits.append(index)
    for cluster in classes.values():
        if len(cluster) > 1:
            assert len({fine(contractions(z)) for z in cluster}) == len(cluster)
    print(
        "coarse groups", len(classes), "separated", len(forms), "possible indices", hits
    )
    return hits


if __name__ == "__main__":
    screen(sys.argv[1])
