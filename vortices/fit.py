"""Optional floating search. Run with one BLAS thread. The verifier needs no NumPy."""

import json
import numpy as np
from polys import basis, groups, column, orbit, cross, inner


def solve(m, b, target):
    vs = list(basis(m, b))
    columns = [groups(column(v)) for v in vs]
    g = np.empty((len(vs), len(vs)))
    for j, h in enumerate(columns):
        for i in range(j + 1):
            g[i, j] = g[j, i] = float(inner(columns[i], h))
    a = np.array([float(inner(h, target)) for h in columns])
    x = np.array([float(cross(column(v))) for v in vs])
    g = np.block([[g, x[:, None]], [x[None, :], np.array([[7.5 + 18 * np.log(0.75)]])]])
    a = np.append(a, 1.0)
    coeff = np.linalg.solve(g, a)
    print(
        b,
        len(vs),
        float(inner(target, target)) - a @ coeff,
        np.abs(coeff).max(),
        np.linalg.cond(g),
        flush=True,
    )
    return vs, coeff


if __name__ == "__main__":
    target = groups({v: 1 for v in orbit((2, 0, 0, 0, 0, 0))})
    for b in [0, 1, 2, 3, 4, 5]:
        vs, c = solve(2, b, target)
    witness = {
        "b": b,
        "scale": 10**7,
        "phase": round(float(c[-1]) * 10**7),
        "orbit_coeffs": [round(float(x) * 10**7) for x in c[:-1]],
    }
    print(json.dumps(witness))
