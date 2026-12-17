"""Exact characteristic tests on the tight path and numerical weighted search."""

from itertools import combinations
import numpy as np
import sympy as sp
from strips import parts
from verify import sector, dom

rng = np.random.default_rng(5511785)
count = 0
for n in range(2, 33):
    path = sp.zeros(n)
    for i in range(1, n):
        v = sp.zeros(n, 1)
        v[i - 1], v[i] = 1, -1
        path += i * (n - i) * v * v.T
    x = sp.Symbol("x")
    assert path.charpoly(x).as_expr() == sp.expand(
        sp.prod(x - j * (j + 1) for j in range(n))
    )
    for rep in range(40):
        w = rng.integers(0, 20, (n, n))
        w = np.triu(w, 1)
        w = w + w.T
        for i in range(1, n):
            w[i, i - 1] = w[i - 1, i] = 1 + int(w[i, i - 1])
        values, V = np.linalg.eigh(np.diag(w.sum(axis=1)) - w)
        order = np.argsort(V[:, 1])
        a = w[order][:, order]
        ratios = [a[:i, i:].sum() / (i * (n - i)) for i in range(1, n)]
        assert min(ratios) <= values[1] / 2 + 1e-10
        count += 1
print("tight integer path spectra", 31, "numerical prefix cuts", count)

# Direct search beyond the recursively constructed graphs.
best = (2,)
trials = 0
for n in range(4, 8):
    shapes = list(parts(n))[1:]
    ij = list(combinations(range(n), 2))
    # np.linalg.eigvals is used on full rational matrices evaluated at floating precision.
    matrices = {}
    for a in shapes:
        matrices[a] = np.array(
            [sector(a, [(i, j, 1)]).tolist() for i, j in ij], dtype=float
        )
    for step in range(80):
        w = rng.integers(0, 12, len(ij))
        if step % 2:
            w = w * (rng.random(len(ij)) < 0.35)
        energies = {}
        for a in shapes:
            spec = np.linalg.eigvals(np.tensordot(w, matrices[a], axes=1))
            assert max(abs(spec.imag)) < 1e-7
            energies[a] = min(spec.real)
        for a, b in combinations(shapes, 2):
            if dom(a, b) and energies[a] > 1e-7:
                trials += 1
                best = min(
                    best, (energies[b] / energies[a], a, b, n, tuple(map(int, w)))
                )
print("comparisons", trials, "lowest sampled ratio", best)
assert best[0] >= 2 / 3 - 1e-7
