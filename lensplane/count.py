"""Check a rational candidate for 33 images, or replay the baseline counts."""

import sys
import json
from project import H, V, Q, Pair, polynomial, data
from flint import fmpq_poly


def variations(signs):
    return sum(a != b for a, b in zip(signs, signs[1:]))


def count(p):
    if not p or p.degree() != 33:
        raise ValueError("degree must be 33")
    a, b = p, p.derivative()
    signs = []
    while a:
        signs.append((1 if a.leading_coefficient() > 0 else -1, a.degree()))
        if not b:
            break
        r = (-(fmpq_poly(a) % fmpq_poly(b))).numer()
        a, b = b, r // r.content() if r else r
    if signs[-1][1] != 0:
        raise ValueError("multiple projected root")
    return variations([k * (-1) ** d for k, d in signs]) - variations(
        [k for k, d in signs]
    )


def require(ok):
    if not ok:
        raise ValueError("invalid parameters or certificate")


def distinct(items):
    d = dict(items)
    require(len(d) == len(items))
    return d


def rational(x):
    require(type(x) is str and 1 <= len(x) <= 1000)
    pieces = x.split("/")
    require(len(pieces) <= 2)
    require(
        all(
            a.removeprefix("-").isascii() and a.removeprefix("-").isdecimal()
            for a in pieces
        )
    )
    if len(pieces) == 2:
        require(int(pieces[1]) > 0)
        return Q(int(pieces[0]), int(pieces[1]))
    return Q(int(pieces[0]))


def parse(text):
    d = json.loads(text, object_pairs_hook=distinct)
    require(type(d) is dict and set(d) == {"A", "B", "M", "N", "w", "beta"})

    def coord(c):
        require(type(c) is list and len(c) == 2)
        return Pair(*map(rational, c))

    a, b = ([coord(c) for c in d[k]] for k in ("A", "B"))
    for pt in (a, b):
        require(len(pt) == 2 and (pt[0].x != pt[1].x or pt[0].y != pt[1].y))
    m, n = ([rational(c) for c in d[k]] for k in ("M", "N"))
    require(all(type(d[k]) is list for k in ("M", "N", "A", "B")))
    require(len(m) == len(n) == 2 and min(m + n) > 0)
    beta = rational(d["beta"])
    require(0 < beta < 1)
    return coord(d["w"]), a, b, m, n, beta


def resultant(lens):
    g = polynomial(Pair(H - V, V), *lens)
    d = g.x.resultant(g.y, "v")
    p = [Q(0)] * 34
    for (i, a, b, c), v in d.terms():
        require(a == b == c == 0 and i <= 33)
        p[i] = v
    return fmpq_poly(p).numer()


def candidate(text):
    k = count(resultant(parse(text)))
    require(k == 33)
    return k


def replay():
    for x, y, d, goal in [
        (0, 0, 1, 31),
        (0, 1, 10000, 31),
        (0, 1, 1000, 29),
        (1, 0, 1000, 27),
    ]:
        w = Pair(Q(x, d), Q(y, d))
        k = count(resultant(data(w)))
        print("source", w.x, w.y, "images", k)
        require(k == goal)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        replay()
    else:
        with open(sys.argv[1]) as f:
            print("verified images", candidate(f.read()))
