"""Optional numerical search and rational recovery. Not required for verification."""

from pathlib import Path
import sys
import json
from lower import source, original, positive, require, gram, Q, t, S, r, H
import flint as F
import numpy as np
import scipy.linalg as la

if len(sys.argv) != 3:
    raise SystemExit("usage: python search.py SOURCE_TAR NEW_JSON")
AV = original(source(sys.argv[1]))


def equation(V, M, power):
    slots = [
        i
        for i, (a, b) in enumerate(V)
        if all(not any(u.degrees()[5:14]) for u in (a, b) if u)
    ]
    # Scalar coefficients on the axis y=0
    D = {}
    for ii, i in enumerate(slots):
        for jj in range(ii + 1):
            j = slots[jj]
            poly = t**power * (V[i][0] * V[j][0] + V[i][1] * V[j][1])
            for m, c in poly.terms():
                if not m[1]:
                    if m not in D:
                        D[m] = np.zeros((len(slots), len(slots)))
                    D[m][ii, jj] = D[m][jj, ii] = float(c)
    T = np.array([[float(x) for x in row] for row in M])
    Z = la.inv(la.inv(T)[np.ix_(slots, slots)])
    return slots, la.cholesky((Z + Z.T) / 2, lower=True), D


blocks = [equation(V, M, k) for k, V, M in AV]
mons = sorted(set().union(*(d.keys() for _, _, d in blocks)))
W = []
Qraw = []
for slots, W0, d0 in blocks:
    arr = np.array([d0.get(m, np.zeros_like(W0)) for m in mons])
    W.append((W0.T @ arr @ W0).reshape(len(mons), -1))
    Qraw.append(arr.reshape(len(mons), -1))
W = np.hstack(W)
Qraw = np.hstack(Qraw)
print("system shape", W.shape)


def vector(poly):
    val = poly.to_dict()
    assert not any((not m[1]) and m not in mons for m in val)
    return np.array([float(val.get(m, 0)) for m in mons])


D1 = vector(t * t * r * H**3)
D2 = vector((2 * t * S - t * t * r) * H**3)


def pieces(x):
    off = 0
    for s, R, dd in blocks:
        n = len(s)
        yield x[off : off + n * n].reshape(n, n)
        off += n * n


scale = la.norm(W, axis=1)
w1 = W / scale[:, None]
a1, b1 = D1 / scale, (D2 - D1) / scale
a1, b1 = a1 * 1e-7, b1 * 1e-7
u, s, v = la.svd(w1, full_matrices=False)
rnk = (s > 1e-10).sum()
print(rnk, s[rnk - 2 : rnk + 2], la.norm(w1))
v = v[:rnk]
z1 = (u[:, :rnk].T @ a1) / s[:rnk]
z2 = (u[:, :rnk].T @ b1) / s[:rnk]
target = v.T @ (z1 - z2 * (z2 @ z1) / (z2 @ z2))


def proj(x):
    c = v @ x
    return x - v.T @ (c - z2 * (z2 @ c) / (z2 @ z2))


def vals(x):
    return [la.eigh(A) for A in pieces(x)]


def pack(mats):
    return np.concatenate([a.ravel() for a in mats])


def info(x):
    eig = vals(x)
    print(
        "eta",
        ((v @ x - z1) @ z2) / (z2 @ z2),
        "max",
        max(w[-1] for w, z in eig),
        flush=True,
    )


def attempt(cut, start, num):
    x = start.copy()
    y = x.copy()
    for it in range(num):
        e = vals(y)
        cost = sum(np.sum(np.maximum(0, w - cut) ** 2) for w, z in e)
        if cost < 1e-16:
            return y
        err = pack([(z * np.maximum(0, w - cut)) @ z.T for w, z in e])
        nx = y - proj(err)
        y = nx + (it / (it + 3)) * (nx - x)
        x = nx
    return x


info(target)
ans = target.copy()
for cut in [1.01, 1.0, 0.995, 0.99]:
    ans = attempt(cut, ans, 245)
    info(ans)

# Linear response in the original coordinates.
alpha = Q(412118595365659, 10**15)
delta = Q(1, 10**7)
# Pull the whitened response back to the original basis.
rawmats = [R @ ((X + X.T) / 2) @ R.T for X, (_, R, _) in zip(pieces(ans), blocks)]
keys = []
columns = []
idx = 0
for j, (slots, R, dct) in enumerate(blocks):
    for s1, i1 in enumerate(slots):
        for s2, i2 in enumerate(slots[: s1 + 1]):
            keys.append((j, i1, i2, s1, s2))
            columns.append(Qraw[:, idx + s1 * len(slots) + s2] * (1 if s2 == s1 else 2))
    idx += len(slots) ** 2
Y = np.array(columns).T
assert np.max(abs(Y - np.rint(Y))) == 0
Y = Y.astype(int)
d = delta * (t**2 * r + alpha * (2 * t * S - 2 * t**2 * r)) * H**3
des = d.to_dict()
rhs = [des.get(m, Q(0)) for m in mons]
Z = np.array([float(q) for q in rhs])
Y0 = np.array([rawmats[j][a, b] for j, _, _, a, b in keys])
print(len(keys), "residual", np.max(abs(Y @ Y0 - Z)), "rank", np.linalg.matrix_rank(Y))
_, T, piv = la.qr(Y, mode="economic", pivoting=True)
rank = (np.abs(T.diagonal()) > 1e-8).sum()
cp = piv[:rank]
_, T, pr = la.qr(Y[:, cp].T, mode="economic", pivoting=True)
rp = pr[:rank]
print("QR rank", rank)
P = F.fmpq_mat(Y[rp][:, cp].tolist())
Aq = F.fmpq_mat(Y.tolist())
den = 10**19
q0 = F.fmpq_mat([[Q(round(y * den), den)] for y in Y0])
diff = F.fmpq_mat([[x] for x in rhs]) - Aq * q0
dz = P.solve(F.fmpq_mat([[diff[int(i), 0]] for i in rp]))
for i, j in enumerate(cp):
    q0[int(j), 0] += dz[i, 0]
assert Aq * q0 == F.fmpq_mat([[x] for x in rhs])
record = {"delta": str(delta), "alpha": str(alpha), "adjustments": []}
residual = d
for b, (u, V, M) in enumerate(AV):
    B = [[Q(0) for jj in row] for row in M]
    for k, (j, i1, i2, s1, s2) in enumerate(keys):
        if j != b or not q0[k, 0]:
            continue
        c = q0[k, 0]
        B[i1][i2] = B[i2][i1] = c
        record["adjustments"].append([b, i1, i2, str(c)])
    residual -= t**u * gram(V, B)
    N = [[a - bb for a, bb in zip(xrow, yrow)] for xrow, yrow in zip(M, B)]
    print(
        "check",
        b,
        "minimum eigenvalue",
        la.eigvalsh(np.array([[float(x) for x in row] for row in N]))[0],
    )
    positive(N)
print("residual", len(residual.to_dict()))
require(residual == 0)
print(len(json.dumps(record)), len(record["adjustments"]))
with Path(sys.argv[2]).open("x") as out:
    out.write(json.dumps(record, separators=(",", ":")) + "\n")
