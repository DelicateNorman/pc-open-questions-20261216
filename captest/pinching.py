"""Finite tests of common phases, including degenerate and missing outcomes."""

from itertools import product
import numpy as np

rng = np.random.default_rng(81220)


def power(a, n):
    x = np.ones((1, 1))
    for _ in range(n):
        x = np.kron(x, a)
    return x


def check(n, labels, p, q):
    N = len(labels)
    d = len(q)
    rows = rng.standard_normal((N, 3)) + 1j * rng.standard_normal((N, 3))
    for i in range(d):
        ids = np.array(labels) == i
        rows[ids] *= np.sqrt(p[i]) / np.linalg.norm(rows[ids])
    rho = rows @ rows.conj().T
    fac = np.sqrt(np.divide(q, p, out=np.zeros(d), where=np.array(p) > 0))
    a = np.diag(fac[labels])
    sigma = a @ rho @ a
    for i in range(d):
        if not p[i]:
            pos = labels.index(i)
            sigma[pos, pos] = q[i]
    R = power(rho, n)
    S = power(sigma, n)
    avg = np.zeros_like(R)
    # One shared phase per spectral block; the last is redundant.
    for pair in product(range(n + 1), repeat=d - 1):
        phase = np.exp(2j * np.pi * np.array(pair + (0,)) / (n + 1))
        x = phase[labels]
        avg += power(sigma * np.outer(x, x.conj()), n) / (n + 1) ** (d - 1)
    words = np.array(list(product(labels, repeat=n)))
    counts = np.array([(words == j).sum(1) for j in range(d)]).T
    mask = (counts[:, None, :] == counts[None, :, :]).all(axis=2)
    assert np.max(abs(avg - mask * S)) < 3e-14
    supported = ~counts[:, np.array(p) == 0].any(axis=1)
    ratio = np.prod((fac**2) ** counts, axis=1)
    exact = ratio[:, None] * mask * R
    assert np.max(abs(avg[supported] - exact[supported])) < 3e-14
    nonzero = np.flatnonzero(supported)
    trimmed = nonzero[ratio[nonzero] >= np.median(ratio[nonzero])]
    types = len(set(map(tuple, counts[trimmed])))
    sub = np.ix_(trimmed, trimmed)
    slack = avg[sub] * types / min(ratio[trimmed]) - R[sub]
    assert np.linalg.eigvalsh(slack).min() > -2e-13
    decorrelated = power(sigma * np.equal.outer(labels, labels), n)
    assert np.max(abs(decorrelated - avg)) > 1e-6
    print("copies", n, "dim", N, "supported", len(nonzero), "retained types", types)


for n in [2, 3, 4]:
    check(n, [0, 0, 1, 2], [0.35, 0.65, 0], [0.1, 0.25, 0.65])
    check(n, [0, 1, 2], [0.32, 0.4, 0.28], [0.13, 0.15, 0.72])
    check(n, [0, 1], [0.5, 0.5], [0.95, 0.05])
