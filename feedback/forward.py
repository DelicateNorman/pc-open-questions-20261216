"""Differentiate Dirichlet solves with respect to all initial conductances."""
from itertools import combinations
from pathlib import Path
import json

import numpy as np
from sympy import Matrix, GF
from sympy.polys.matrices import DomainMatrix

import verify


def forward(n, p, g):
    # Opposite internal orientation, centered input voltages +/-1.
    m = len(g)
    edges = [(i, None) for i in range(n)] * 2 + list(combinations(range(n), 2))
    incidence = np.zeros((m, n), dtype=np.int64)
    for e, (i, j) in enumerate(edges):
        if j is None:
            incidence[e, i] = 1
        else:
            incidence[e, i] = -1
            incidence[e, j] = 1
    B = incidence
    ext = np.array([1]*n + [-1]*n + [0]*(m-2*n), dtype=np.int64)
    unit = np.eye(n, dtype=np.int64)
    G = [np.array(g, dtype=np.int64) % p]
    J = [np.eye(m, dtype=np.int64)]
    K, potential, adj, drop, probe = [], [], [], [], []
    delta_drop, delta_probe, pulled = [], [], []
    half = (p+1)//2
    for r in range(m-2):
        K.append((B.T * G[r]) @ B % p)
        if not r:
            solve = np.array(Matrix(K[0].tolist()).inv_mod(p).tolist(), dtype=np.int64)

        def coeff(rhs, history):
            for i in range(1, r+1):
                rhs = rhs - K[i] @ history[r-i]
            history.append(solve @ (rhs % p) % p)
            return history[-1]

        u = coeff(G[r][:n]-G[r][n:2*n], potential)
        z = coeff(unit[:, :2] * int(r == 0), adj)
        drop.append(((ext if r == 0 else 0) - B @ u) % p)
        probe.append(B @ z % p)
        velocities = sum(drop[j][:, None]*probe[r-j] for j in range(r+1)) % p * half % p
        if not r:
            initial = velocities[:, 0]
        pulled.append((velocities[:, 1] - sum(J[j] @ pulled[r-j]
                                               for j in range(1, r+1))) % p)
        if r == m-3:
            break
        # The only inverse used in the solves is K(0)^-1. Differentiate
        # the balance laws directly; no Hessian or inverse flow Jacobian.
        du_rhs = sum(drop[j][:, None]*J[r-j] for j in range(r+1))
        dz_rhs = -sum(probe[j][:, :1]*J[r-j] for j in range(r+1))
        coeff(B.T @ (du_rhs % p), delta_drop)
        coeff(B.T @ (dz_rhs % p), delta_probe)
        variation = sum(
            drop[j][:, None]*(B @ delta_probe[r-j] % p)
            - probe[j][:, :1]*(B @ delta_drop[r-j] % p)
            for j in range(r+1))
        inv = pow(r+1, -1, p)
        J.append(variation % p * half % p * inv % p)
        G.append(velocities[:, 0] * inv % p)
    return np.vstack([initial] + pulled)


def determinant(A, p):
    return int(DomainMatrix.from_list(A[:, :-1].tolist(), GF(p)).det()) % p


def compare():
    cases = json.loads(Path(__file__).with_name("witnesses.json").read_text())
    assert [x["n"] for x in cases] == list(range(2, 13))
    for obj in cases:
        n, g = obj["n"], obj["g"]
        assert obj["p"] == 1009 and g == list(range(1, n*(n+3)//2+1))
        A = forward(n, 1009, g)
        assert np.array_equal(A, verify.certify(obj))
        assert determinant(A, 1009) == obj["minor"]
        d = determinant(forward(n, 1013, g), 1013)
        assert d
        print(n, "all entries agree mod 1009; mod 1013 minor", d)


if __name__ == "__main__":
    compare()
