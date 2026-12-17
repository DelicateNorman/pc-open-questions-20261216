"""Check selected minors with exact rational polynomials, no activity sampling."""
from pathlib import Path
import json
from itertools import combinations

from flint import fmpq_mat, fmpq_poly as P
from algebra import words, degree, column
from verify import check

BASE = Path(__file__).parent


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def build(r, keys):
    W = list(words(r))
    rows = {k: {} for k in keys}
    for w in W:
        offset = max(0, -degree(w))
        for u, c, e in column(w):
            if u in rows:
                a = rows[u].setdefault(w, P())
                a[e + offset] += c
    return W, {u: {w: v for w, v in row.items() if v} for u, row in rows.items()}


def eliminate(row, pivots):
    while True:
        w = min((i for i in row if i in pivots),
                key=lambda i: pivots[i][0], default=None)
        if w is None:
            if row and all(not v[0] for v in row.values()):
                shift = min(next(k for k, c in enumerate(v) if c) for v in row.values())
                return {j: v.right_shift(shift) for j, v in row.items()}
            return row
        _, e, tail = pivots[w]
        scale = row.pop(w)
        while e and not scale[0]:
            scale = scale.right_shift(1)
            e -= 1
        if e:
            row = {j: a.left_shift(e) for j, a in row.items()}
        for j, a in tail.items():
            t = row.get(j, 0) - scale*a
            if t:
                row[j] = t
            else:
                row.pop(j, None)


def minor(rows):
    """Bareiss elimination with checked divisions; sign is immaterial."""
    mat = [row[:] for row in rows]
    n = len(mat)
    divisor = P([1])
    for k in range(n - 1):
        i = next((i for i in range(k, n) if mat[i][k]), None)
        if i is None:
            return P()
        mat[k], mat[i] = mat[i], mat[k]
        a = mat[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                b = a*mat[i][j] - mat[i][k]*mat[k][j]
                mat[i][j], rem = divmod(b, divisor)
                require(not rem, "inexact division")
        divisor = a
    return mat[-1][-1]


def certify(r, cert):
    schedule, extra = cert["pivots"], cert["extra"]
    keys = [k for k, _ in schedule] + extra
    require(len(keys) == len(set(keys)), "duplicate equation")
    W, rows = build(r, keys)
    pivots = {}
    for k, w in schedule:
        row = eliminate(rows[k], pivots)
        a = row.pop(w, P())
        e = a.degree()
        require(e >= 0 and a == P([a[e]]).left_shift(e), "non-monomial pivot")
        pivots[w] = (len(pivots), e, {j: b/a[e] for j, b in row.items()})
    free = [w for w in W if w not in pivots]
    d = len(free)
    print(f"r={r}: {len(W)} variables, {len(pivots)} monomial pivots, {d} left", flush=True)
    if not d:
        return 0
    residual = [eliminate(rows[k], pivots) for k in extra]
    A = [[row.get(w, P()) for w in free] for row in residual]
    null_bound = d - fmpq_mat([[v(-1) for v in row] for row in A]).rank()
    print(f"z=-1: nullity at most {null_bound}")
    g = P()
    for n, sub in enumerate(combinations(A, d), 1):
        g = g.gcd(minor(sub))
        if not g:
            continue
        h = g
        for factor in [P([0, 1]), P([1, 1])]:
            while True:
                q, rem = divmod(h, factor)
                if rem:
                    break
                h = q
        if h.degree() == 0:
            print(f"examined {n} maximal minors; gcd up to units: {g.factor()}")
            return null_bound
    raise ValueError("inconclusive minors")


if __name__ == "__main__":
    for r, bound in [(4, 0), (8, 2)]:
        c = json.loads((BASE / f"piv{r}.json").read_text())
        require(certify(r, c) == bound, "unexpected bound")
    q = json.loads((BASE / "minus.json").read_text())["terms"]
    mirror = {w[::-1]: v for w, v in q.items()}
    for terms in (q, mirror):
        require(max(map(len, terms)) == 5, "wrong range")
        print(check({"z": -1, "terms": terms}))
    require("UDIUD" in q and "UDIUD" not in mirror, "independence witness")
