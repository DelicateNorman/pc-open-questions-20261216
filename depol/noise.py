"""Stress tests on four qubits. Floating point; not the certificate."""

from itertools import product, combinations
import numpy as np

rng = np.random.default_rng(6812)
bits = np.array(list(product(range(2), repeat=4)))


def layers(a):
    out = []
    for j in range(5):
        z = np.zeros_like(a)
        for sub in combinations(range(4), j):
            b = a.reshape((2,) * 8)
            for i in reversed(range(4)):
                if i not in sub:
                    b = b.trace(axis1=i, axis2=i + b.ndim // 2)
            order = list(sub) + [i for i in range(4) if i not in sub]
            inv = np.argsort(order)
            block = np.kron(b.reshape(2**j, 2**j), np.eye(2 ** (4 - j)))
            z += (
                block.reshape((2,) * 8)
                .transpose(tuple(inv) + tuple(inv + 4))
                .reshape(16, 16)
            )
        out.append(z)
    return out


eye, x, y, z = (
    np.eye(2),
    np.array([[0, 1], [1, 0]]),
    np.array([[0, -1j], [1j, 0]]),
    np.diag([1, -1]),
)


def kron(seq):
    a = np.ones((1, 1))
    for b in seq:
        a = np.kron(a, b)
    return a


paulis = np.stack([kron(s) for s in product([eye, x, y, z], repeat=4)])
wt = np.array([sum(i != 0 for i in s) for s in product(range(4), repeat=4)])


def outer(v):
    return np.outer(v, v.conj()) / np.vdot(v, v)


def noise(A, p):
    return np.einsum(
        "a,aij->ij", (1 - p) ** wt * np.einsum("aij,ji->a", paulis, A) / 16, paulis
    )


def states():
    a = np.eye(16, dtype=complex)
    yield outer(a[0])
    yield outer(a[0] + 1j * a[-1])
    yield outer(a[1] + a[2] + a[4] + a[8])
    yield outer(a[0] + a[3] + a[12] + a[15])
    yield outer(5 * a[0] + 2 * a[bits.sum(1) == 2].sum(0))
    for _ in range(32):
        u = rng.normal(size=(16, 5)) + 1j * rng.normal(size=(16, 5))
        yield outer(u[:, 0])
        yield u @ u.conj().T / np.linalg.norm(u) ** 2
        yield outer(a[0] + u[:, 1] * 10 ** rng.uniform(-7, -1))


def prefix(a):
    return np.linalg.eigvalsh(a)[::-1].cumsum()


r = [1 / 8, 7 / 20, 7 / 20]
ref = layers(outer(np.eye(16, dtype=complex)[0]))
deficits = 0
count = 0
for A in states():
    D = layers(A)
    for i in [0, 1, 2, 4]:
        assert np.max(prefix(D[i]) - prefix(ref[i])) < 1e-10
    assert np.max(prefix(D[3])[4:] - prefix(ref[3])[4:]) < 1e-10
    for k, t in enumerate(r, 2):
        assert prefix(D[3] + t * D[2])[k - 1] <= k + 3 + t * (3 * k + 3) + 1e-10
        deficits += 1
    for p in [0, 1e-6, 0.1, 2 / 11, 14 / 41, 0.48, 0.65, 1, 1 + 1e-6, 4 / 3]:
        B = noise(A, p)
        assert (
            np.max(
                abs(B - sum((p / 2) ** (4 - i) * (1 - p) ** i * D[i] for i in range(5)))
            )
            < 1e-10
        )

        expected = np.sort(np.prod(np.where(bits == 0, 1 - p / 2, p / 2), axis=1))[
            ::-1
        ].cumsum()
        assert max(prefix(B) - expected) < 1e-10
        count += 1
print("four-qubit channel comparisons", count, "weighted prefix checks", deficits)
