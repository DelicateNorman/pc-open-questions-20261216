"""Exact checks of admissible constructions. Use python -B verify.py."""
from sympy import QQ_I as G, QQ

a, b, i = G(-4, 1), G(4, 3), G(0, 1)
f = QQ(2, 5)
A = f*a + (1-f)*b
M = b + 2*f*b*(a-b)/(2*b+(1-f)*(a-b))
C = (A+1/(f/a+(1-f)/b))/2
mid = (M+C)/2
normal = i*(C-M)


def coordinate(z):
    return (z-mid)/normal


def check(test):
    if not test:
        raise ValueError("check failed")


def pure(j, m):
    check(type(m) is int and m > 0 and j in (1, 2))
    return m, m if j == 1 else 0, ((a if j == 1 else b),)*3


def join(axis, left, right):
    check(axis in (1, 2, 3))
    l, p, E = left
    r, q, F = right
    T = tuple((l+r)/(l/x+r/y) if j == axis else (l*x+r*y)/(l+r)
              for j, (x, y) in enumerate(zip(E, F), 1))
    check(all(z.y > 0 for z in T))
    return l+r, p+q, T


def finish(tree):
    m, p, (x, y, z) = tree
    check(5*p == 2*m)
    _, _, T = join(1, tree, (m, p, (x, z, y)))
    check(T == (x, (y+z)/2, (y+z)/2))
    return coordinate(T[1])


def chain(p, q):
    check(len(p) >= 1 and len(q) == 2*len(p)-1)
    tree = join(3, pure(1, p[0]), pure(2, q[0]))
    for j in range(1, len(p)):
        branch = join(2, pure(1, p[j]), pure(2, q[2*j-1]))
        tree = join(3, join(1, tree, branch), pure(2, q[2*j]))
    return finish(tree)


# Each last entry is a strict lower bound in billionths, accurate to one unit.
cases = [
    ([2421, 1579], [1277, 1397, 3326], 251610230),
    ([23, 7, 10], [11, 6, 6, 9, 28], 252331056),
    ([235, 72, 93], [110, 62, 54, 85, 289], 252637239),
    ([23255, 1084, 1129, 1181, 1235, 1291, 1350, 1412, 1476, 1541, 1608, 1682, 1756],
     [9559, 910, 575, 958, 635, 1013, 699, 1070, 768, 1129, 844, 1192, 924, 1258,
      1013, 1327, 1105, 1398, 1206, 1470, 1314, 1551, 1431, 1632, 25019], 253010996),
]


if __name__ == "__main__":
    check(M == G(-22, 46)/13 and C == G(244, 3071)/485)
    check(finish(join(3, pure(1, 2), pure(2, 3))) == -i/2)
    check(finish(join(3, join(2, pure(1, 14), pure(2, 6)), pure(2, 15))) == i/2)
    for p, q, threshold in cases:
        w = chain(p, q)
        check(threshold < w.x * 10**9 < threshold+1)
        print(len(p)-1, "steps; floor(1e9 H) =", int(w.x * 10**9),
              "approx w =", float(w.x), float(w.y))
