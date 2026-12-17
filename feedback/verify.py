"""Exact rank witnesses for the complete interior with two voltage readouts."""
import argparse
from itertools import combinations
import json
from math import isqrt
from pathlib import Path

import numpy as np


def eliminate(A, p, inverse=False):
    """Return inverse, or rank and determinant (square inputs)."""
    a = np.array(A, dtype=np.int64) % p
    n, m = a.shape
    if inverse:
        assert n == m
        a = np.column_stack((a, np.eye(n, dtype=np.int64)))
    i, det = 0, 1
    for j in range(m):
        b = np.flatnonzero(a[i:, j])
        if not len(b):
            continue
        k = i + b[0]
        if i != k:
            det = -det
            a[[k, i]] = a[[i, k]]
        det = det * int(a[i, j]) % p
        a[i] = a[i] * pow(int(a[i, j]), -1, p) % p
        col = a[:, j].copy()
        col[i] = 0
        a = (a - col[:, None] * a[i]) % p
        i += 1
    if not inverse:
        return i, det if i == n == m else 0
    if i != n:
        raise ValueError("singular grounded matrix modulo p")
    return a[:, m:]


def rows(n, p, weights):
    """Taylor transport against the first output's flow."""
    pairs = list(combinations(range(n), 2))
    m = 2*n + len(pairs)
    I = np.eye(n, dtype=np.int64)
    B = np.column_stack([I, I] + [I[i]-I[j] for i, j in pairs])
    a = np.zeros(m, dtype=np.int64)
    a[:n] = 1
    G = [np.array(weights, dtype=np.int64) % p]
    K, R, D, Z, P, H, Y = [], [], [], [], [], [], []
    Z2, DZ = [], []
    W = [np.eye(m, dtype=np.int64)]
    out = []
    for k in range(m-2):
        K.append((B * G[k]) @ B.T % p)
        if k == 0:
            R.append(eliminate(K[0], p, inverse=True))
        else:
            tmp = sum(K[j] @ R[k-j] for j in range(1, k+1)) % p
            R.append(-R[0] @ tmp % p)
        x = sum(R[j] @ G[k-j][:n] for j in range(k+1)) % p
        D.append(((a if k == 0 else 0) - B.T @ x) % p)
        L = B.T @ R[k] % p
        Z.append(L[:, 0])
        Z2.append(L[:, 1])
        P.append(L @ B % p)
        Y.append(sum(D[j]*Z2[k-j] for j in range(k+1)) % p)
        X = sum(D[j]*Z[k-j] for j in range(k+1)) % p
        if k == 0:
            out.append(X)
        out.append(sum(W[j] @ Y[k-j] for j in range(k+1)) % p)
        if k == m-3:
            break
        scale = pow(k+1, -1, p)
        G.append(X * scale % p)
        # Hessian of x_1 = -(diag(D) P diag(Z) + transpose).
        U = sum((D[j][:, None]*P[k-j]) for j in range(k+1)) % p
        DZ.append(U)
        V = sum(DZ[j]*Z[k-j] for j in range(k+1)) % p
        H.append(-(V + V.T) % p)
        W.append(-(sum(W[j] @ H[k-j] for j in range(k+1)) % p)*scale % p)
    A = np.array(out)
    if (A @ G[0] % p).any():
        raise ArithmeticError("radial check failed")
    return A


def certify(obj):
    if type(obj) is not dict or set(obj) != {"n", "p", "g", "minor"}:
        raise ValueError("expected n, p, g, minor")
    n, p, w, det = (obj[k] for k in ("n", "p", "g", "minor"))
    if type(n) is not int or not 2 <= n <= 12:
        raise ValueError("2 <= n <= 12 required")
    m = n*(n+3)//2
    if (type(p) is not int or not m < p <= 4093
            or any(p % j == 0 for j in range(2, isqrt(p)+1))):
        raise ValueError("invalid prime")
    if (type(w) is not list or len(w) != m
            or any(type(t) is not int or not 0 < t <= 10**9 for t in w)):
        raise ValueError("invalid conductances")
    if type(det) is not int or not 0 < det < p:
        raise ValueError("expected a nonzero canonical residue")
    A = rows(n, p, w)
    rank, got = eliminate(A[:, :-1], p)
    if rank != m-1 or det != got:
        raise ValueError(f"minor mismatch or singular: computed {got}")
    return A


def unique(pairs):
    if len(pairs) != len(dict(pairs)):
        raise ValueError("duplicate key")
    return dict(pairs)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", type=Path,
                        default=Path(__file__).with_name("witnesses.json"))
    args = parser.parse_args()
    try:
        cases = json.loads(args.file.read_text(), object_pairs_hook=unique)
        if type(cases) is not list or not 1 <= len(cases) <= 32:
            raise ValueError("supply a list of 1 to 32 witnesses")
        for c in cases:
            A = certify(c)
            print("n", c["n"], "rank", len(A), "minor", c["minor"], "mod", c["p"])
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
