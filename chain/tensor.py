"""Independent energy check by local tensor actions, plus a sign obstruction."""

import json
from pathlib import Path
from fractions import Fraction as Q
from math import lcm
import numpy as np

X = np.array([[0, 1], [1, 0]], dtype=object)
P = np.diag(np.array([0, 1], dtype=object))
V = np.kron(X, P) + np.kron(P, X)
r = json.loads(Path(__file__).with_name("energy.json").read_text())
b = r["size"]
lo = Q(*r["left"])
hi = Q(*r["right"])
u = np.array([0] + r["majorant"], dtype=object)
v = np.array(r["block"], dtype=object)
d = 2**b * lcm(*range(1, b))


def act(w, A, sites):
    t = w.reshape((2,) * b)
    dims = [b - 1 - i for i in sites]
    order = dims + [i for i in range(b) if i not in dims]
    y = A @ t.transpose(order).reshape(len(A), -1)
    return y.reshape(t.shape).transpose(np.argsort(order)).ravel()


B = np.zeros_like(u)
A = np.zeros_like(v)
for i in range(b):
    for j in range(i + 1, b):
        a = d // 2 ** (j - i)
        B += act(u, V, [i, j]) * (a // (b - j + i))
        A += act(v, V, [i, j]) * a
assert B[0] == 0 and min(u[1:]) > 0
# 99/70 is a strict rational upper bound on sqrt(2).
limit = hi - Q(99, 70 * 2 ** (b - 1))
assert all(
    int(B[j]) * limit.denominator < int(u[j]) * limit.numerator * d
    for j in range(1, len(u))
)
norm = int(v @ v)
within = Q(int(v @ A), norm * d)


def reduced(j):
    t = np.moveaxis(v.reshape((2,) * b), b - 1 - j, 0).reshape(2, -1)
    return t @ t.T


# Drop distant blocks for an independent lower bound; all entries are nonnegative.
assert min(v) >= 0
sigma = [reduced(i) for i in range(b)]
near = sum(
    Q(int(np.trace(V @ np.kron(s, t))), norm**2 * 2 ** (b + j - i))
    for i, s in enumerate(sigma)
    for j, t in enumerate(sigma)
)
assert (within + near) / b < lo
assert (within + near + near / 2**b) / b > lo
print(
    "trial including first and second neighboring blocks exceeds",
    lo,
    "; all tensor inequalities below",
    hi,
)

Z = np.diag([1, -1])
eye = np.eye(2, dtype=int)


def string(w):
    a = np.eye(1, dtype=object)
    for c in w:
        a = np.kron(a, {"I": eye, "X": X, "Z": Z}[c])
    return a


def path(terms):
    y = string("XII")
    for w in terms:
        H = string(w) * (-1 if "Z" in w else 1)
        y = H @ y - y @ H
    return y


left = path(["ZIX", "XII", "XZI"])
right = path(["ZXI", "IZX", "IXI"])
assert np.array_equal(left, -right) and np.max(abs(left)) == 8
print("nonzero opposite signs on two three-step commutator paths")
