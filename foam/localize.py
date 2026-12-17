"""Numerical stress tests of the localization inequalities, not asymptotic proofs."""

import numpy as np


def tri(a, b):
    return np.diag(a) + np.diag(b, 1) + np.diag(b, -1)


def gap(H):
    vals, w = np.linalg.eigh(H)
    # Sum the other squares directly instead of subtracting nearly equal numbers.
    i = np.abs(vals).argmax()
    return np.delete(vals, i) @ np.delete(vals, i), np.abs(w[:, i]).argmax()


def audit(a, b):
    d = len(a)
    nu = np.arange(d - 1, 0, -1)
    u = b - np.sqrt(nu)
    H0 = tri(a, u)
    E0, j = gap(H0)
    inside = np.abs(np.arange(d) - j) <= 1
    bond = inside[1:] & inside[:-1]
    x = a[~inside] @ a[~inside] + 2 * u[~bond] @ u[~bond]
    h = np.where(bond, b, u)
    H = tri(a, h)
    S = np.sum(H**2)
    E, _ = gap(H)
    tol = 2e-12 * (1 + S)
    assert x <= 20 * E0 + tol and x <= 160 * (E + d) + tol
    if sum(bond) == 2:
        assert np.prod(b[bond]) ** 2 <= S * (E + tol)
    assert np.prod(np.maximum(1, b[bond] ** 2 / d)) <= (1 + S / d) * (1 + (E + tol) / d)
    assert abs(np.trace(H @ H @ H)) <= np.sqrt(S) * (S - E / 2 + tol)
    return int(sum(bond))


rng = np.random.default_rng(7123491)
tally = [0, 0, 0]
for d in [1, 2, 3, 4, 9, 16, 32]:
    nu = np.arange(d - 1, 0, -1)
    for _ in range(100):
        a = rng.normal(size=d)
        b = np.sqrt(rng.chisquare(nu)) if d > 1 else np.empty(0)
        tally[audit(a, b)] += 1
    for k in range(d):
        for y in [1, 10, 1000, 1e6]:
            for op in [-1, 1]:
                a = np.zeros(d)
                b = np.sqrt(nu)
                a[k] = op * y
                if k + 1 < d:
                    a[k + 1] = op * y
                    b[k] += y
                tally[audit(a, b)] += 1
                if 0 < k < d - 1:
                    b[k - 1] += y
                    tally[audit(a, b)] += 1
print("cases by number of exceptional bonds", tally)

print("NumPy version", np.__version__)
