"""Independently check the local entries on padded intervals and the full
commutator on small cycles. All products are exact integers."""
from itertools import product
import numpy as np
from algebra import expand, column, words
from direct import states, transfer, matrix


def bare(rows, w):
    factors = {"U": [[0, 0], [1, 0]], "D": [[0, 1], [0, 0]],
               "I": [[1, 0], [0, 1]], "X": [[0, 0], [0, 1]]}
    v = np.ones((len(rows), len(rows)), dtype=np.int64)
    for j, c in enumerate(w):
        a = np.array([u[j] for u in rows])
        v *= np.array(factors[c])[a[:, None], a[None, :]]
    return v


def change(rows):
    x = np.array(rows, dtype=np.int64)
    Z = ((1-x)@x.T == 0).astype(np.int64)
    D = (-1)**x.sum(axis=1)
    inv = Z * D[:, None] * D[None, :]
    assert np.array_equal(Z@inv, np.eye(len(rows), dtype=int))
    return Z, inv, D


def path(r):
    rows = [x for x in product((0,1), repeat=r+2)
            if all(a+b < 2 for a, b in zip(x, x[1:]))]
    Z, inv, _ = change(rows)
    count = 0
    known = {}
    for w in words(r):
        if len(w) != r:
            continue
        truth = inv@bare(rows, "I"+w+"I")@Z
        out = np.zeros_like(truth)
        for v, c in expand(w):
            if v not in known:
                known[v] = bare(rows, v)
            out += c*known[v]
        assert np.array_equal(out, truth), w
        count += 1
    return count


def cycle(r):
    n = 2*(r+2)+1
    rows = states(n)
    Z, inv, D = change(rows)
    count = 0
    memo = {}
    # Test on the original Q T - T Q, stripping factors on its two sides.
    for z in (-2, 1, 3):
        T = transfer(rows,z)
        R = np.array([z**sum(y) for y in rows])
        for w in words(r):
            Q = matrix(rows, {w: 1})
            L = inv@(Q@T - T@Q)
            scale = z**(n//2)
            truth = ((L*(scale//R))@inv.T)*D
            result = np.zeros_like(truth)
            for v,c,e in column(w):
                if v not in memo:
                    memo[v] = matrix(rows, {v: 1})
                result += c*z**(n//2+e)*memo[v]
            assert np.array_equal(result,truth), (w,z)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print("absolute interval expansions:", sum(path(i) for i in range(1,7)))
    print("full transformed commutators:", cycle(3))
