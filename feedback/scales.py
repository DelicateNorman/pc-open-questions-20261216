"""Exact scaling probes, using physical-coordinate Taylor coefficients."""
from itertools import combinations
from math import factorial

from sympy import Matrix, Rational as Q, diag, eye, zeros


def probe(h, eps):
    n = h+2
    I = eye(n)
    pairs = list(combinations(range(n), 2))
    B = Matrix.hstack(I, I, *(I[:, i]-I[:, j] for i, j in pairs))
    m = B.cols
    a = Matrix([1]*n + [0]*(m-n))
    high = [Q(1, 3), Q(2, 3)] + [eps*i/3 for i in range(1, h+1)]
    low = [Q(2, 3), Q(1, 3)] + [eps*i*2/3 for i in range(1, h+1)]
    G = [Matrix(high+low+[0]*len(pairs))]
    K, R, D, Z, U, J, Y = [], [], [], [], [], [], []
    W = [eye(m)]
    H, y = zeros(m), zeros(m, 1)
    for i in range(2, n):
        c = 2*n+pairs.index((0, i))
        d = 2*n+pairs.index((1, i))
        r = zeros(m, 1)
        r[i], r[i+n], r[d] = Q(2, 3), -Q(1, 3), Q(1, 3)
        H[:, c] = r/(i-1)
        H[c, :] = r.T/(i-1)
        y[d] = -Q(1, 3)
    defects = []
    for k in range(2*h+1):
        K.append(B*diag(*G[k])*B.T)
        if not k:
            R.append(K[0].inv())
        else:
            R.append(-R[0]*sum((K[t]*R[k-t] for t in range(1, k+1)), zeros(n)))
        x = sum((R[t]*G[k-t][:n, :] for t in range(k+1)), zeros(n, 1))
        D.append(diag(*((a if not k else zeros(m, 1))-B.T*x)))
        Z.append(B.T*R[k])
        V = sum((D[t]*Z[k-t] for t in range(k+1)), zeros(m, n))
        Y.append(V[:, 1])
        if k:
            y = -H*y
            actual = factorial(k)*sum((W[t]*Y[k-t] for t in range(k+1)), zeros(m, 1))
            defects.append(max(map(abs, actual-y)))
        if k == 2*h:
            break
        G.append(eps*V[:, 0]/(k+1))
        U.append(sum((D[t]*Z[k-t]*B for t in range(k+1)), zeros(m)))
        L = sum((U[t]*diag(*Z[k-t][:, 0]) for t in range(k+1)), zeros(m))
        J.append(-eps*(L+L.T))
        W.append(-sum((W[t]*J[k-t] for t in range(k+1)), zeros(m))/(k+1))
    return defects


if __name__ == "__main__":
    for h in (1, 2, 3):
        first = probe(h, Q(1, 10**4))
        second = probe(h, Q(1, 10**7))
        assert all(900*b < a < 1100*b for a, b in zip(first, second))
        print(h, "hidden; max errors at 1e-4 and 1e-7:", float(max(first)), float(max(second)))
