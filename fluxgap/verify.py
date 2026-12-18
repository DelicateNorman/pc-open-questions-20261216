import json
import sys


def require(b, msg):
    if not b:
        raise ValueError(msg)


def encode(n, terms):
    A = [[0] * n for _ in range(n)]
    for i, j, k in terms:
        for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
            A[a][b] ^= 1 << c
            A[a][c] ^= 1 << b
    return A


def rank(rows):
    piv = {}
    for v in rows:
        while v:
            i = v.bit_length()
            if i not in piv:
                piv[i] = v
                break
            v ^= piv[i]
    return len(piv)


def histogram(n, terms):
    base = encode(n, terms)
    rows = [0] * n
    hist = [0] * (n + 1)
    for j in range(1, 1 << n):
        direction = (j & -j).bit_length() - 1
        rows = [x ^ y for x, y in zip(rows, base[direction])]
        k = n - rank(rows)
        hist[k] += 1
    return hist


def verify(obj):
    require(
        type(obj) is dict and set(obj) == {"n", "triples", "nullities", "rank"},
        "fields",
    )
    n = obj["n"]
    require(type(n) is int and n in range(4, 19, 2), "dimension")
    t = obj["triples"]
    require(
        type(t) is list
        and all(
            type(a) is list
            and len(a) == 3
            and all(type(k) is int for k in a)
            and 0 <= a[0] < a[1] < a[2] < n
            for a in t
        ),
        "basis triple",
    )
    require(len(t) == len(set(map(tuple, t))), "duplicate")
    h = histogram(n, t)
    require(
        type(obj["nullities"]) is list
        and all(type(x) is int for x in obj["nullities"])
        and obj["nullities"] == h,
        "histogram",
    )
    R = (1 << n) + sum(v << k for k, v in enumerate(h))
    require(type(obj["rank"]) is int and R == obj["rank"], "rank")
    return R


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate key")
    return dict(pairs)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as f:
        items = json.load(f, object_pairs_hook=unique)
    require(type(items) is list and items, "records")
    for obj in items:
        print(obj["n"], verify(obj), obj["nullities"])
