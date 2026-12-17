"""Independent reconstruction from local swaps; no imported verifier formulas."""

from itertools import permutations, product, combinations
from functools import cache
from pathlib import Path
import json
import sympy as sp
import numpy as np

eye = sp.eye(8)
bits = list(product((0, 1), repeat=3))


def perm(s):
    return sp.Matrix(8, 8, lambda a, b: int(bits[a] == tuple(bits[b][j] for j in s)))


F = perm((2, 1, 0))
R = perm((1, 0, 2))
sym = sum([perm(p) for p in permutations(range(3))], sp.zeros(8)) / 6
s = (eye + R) / 2 - sym
t = (eye - R) / 2
u = 2 * s * F * t
G = [sym, s, u, u.T, 3 * t]
assert u * u.T == 3 * s and u.T * u == 3 * t
assert s + t + sym == eye
assert s * u == u and u * t == u
for i, a in enumerate(G):
    assert R * a == (-1 if i in (3, 4) else 1) * a
    assert a * R == (-1 if i in (2, 4) else 1) * a


def transform(A, site):
    if site < 0:
        return A
    # Two dimensional spin-flipped transpose: I tensor partial trace minus matrix.
    z = sp.zeros(8)
    mask = 4 >> site
    for i, j in product(range(8), repeat=2):
        if not (i ^ j) & mask:
            z[i, j] = A[i, j] + A[i ^ mask, j ^ mask]
    return z - A


def fill(A):
    return transform(A, 2) + A


def coords(A):
    b = [(g.T * A).trace() / (g.T * g).trace() for g in G]
    assert sum([x * g for x, g in zip(b, G)], sp.zeros(8)) == A
    return b


def as_int(vals):
    # Common factor on every site, including in the target.
    out = np.array([36 * x for x in vals], dtype=object)
    assert all(x.is_integer for x in out.flat)
    return np.array(list(map(int, out.flat)), dtype=object).reshape(out.shape)


rows = []
for site in [-1, 0, 2]:
    for comp in (0, 1):
        rows.append(
            [
                as_int(coords(fill(b) if comp else b))
                for b in (transform(g, site) for g in G)
            ]
        )
w_id = as_int(coords(eye))
w_swap = as_int(coords(F))


@cache
def joint(index, word):
    v = rows[index]
    return outer([v[j] for j in word])


def outer(seq):
    a, b, c, d = seq
    return np.multiply.outer(np.multiply.outer(a, b), np.multiply.outer(c, d))


def symmetrize(a):
    # 24 site permutations, transpose, even parity in bra and ket.
    z = sum(a.transpose(i) for i in permutations(range(4)))
    h = [0, 1, 3, 2, 4]
    y = z + z[np.ix_(h, h, h, h)]
    signs = [1, 1, 1, -1, -1]
    y *= 1 + outer([signs] * 4)
    signs = [1, 1, -1, 1, -1]
    y *= 1 + outer([signs] * 4)
    return y


def target(k, j):
    ref = {2: 3 * k + 3, 3: k + 3}[j]
    f = ref * outer([w_id] * 4)
    for subset in combinations(range(4), j):
        f -= k * outer([w_swap if i in subset else w_id for i in range(4)])
    return symmetrize(f)


def ray(k, label, v):
    side, r = divmod(label, 15)
    tag, m = divmod(r, 5)
    strings = list(product((0, 1), repeat=m))
    f = np.zeros((5, 5, 5, 5), dtype=object)
    for i, j in product(range(len(v)), repeat=2):
        if not v[i] * v[j]:
            continue
        word = (0,) * (4 - m) + tuple(
            1 + 2 * a + b for a, b in zip(strings[i], strings[j])
        )
        a = k * joint(2 * tag, word)
        if side:
            a = joint(2 * tag + 1, word) - a
        f += a * (v[i] * v[j])
    return symmetrize(f)


data = json.loads(Path(__file__).with_name("rays.json").read_bytes())
for k in (2, 3, 4):
    columns = [-target(k, 2)] + [ray(k, i, v) for i, v in data[str(k)]]
    A = sp.Matrix([list(t.flat) for t in columns]).T
    b = sp.Matrix(list(target(k, 3).flat))
    sel = A.T.rref()[1]
    assert len(sel) == 16
    z = A[list(sel), :].inv() * b[list(sel), :]
    assert A * z == b and min(z) > 0
    assert z[0] <= (sp.Rational(1, 8) if k == 2 else sp.Rational(7, 20))
    print("rank", k, "ratio", z[0], "full equations", len(b))
