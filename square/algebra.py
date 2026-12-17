"""Local hard-square commutator after the subset-basis change. See reduction.md."""

SWAP = str.maketrans("UD", "DU")
BITS = dict(I=0, U=1, D=2, X=3)


def valid(w):
    return (all(x in BITS for x in w)
            and not any(BITS[a] & BITS[b] for a, b in zip(w, w[1:])))


def words(r):
    frontier = list("UDX")
    for _ in range(r):
        for w in frontier:
            if w[-1] != "I":
                yield w
        frontier = [w + x for w in frontier for x in BITS if not BITS[x] & BITS[w[-1]]]


def degree(w):
    return w.count("U") - w.count("D")


def expand(w):
    """Absolute, untrimmed terms on I w I, with the original boundary bits zero."""
    seq = [("", 1)]
    padded = "II" + w + "II"
    for left, x, right in zip(padded, padded[1:], padded[2:]):
        if x == "U":
            options = [("U", 1)]
        elif x == "X":
            options = [("X", 1), ("U", 1)]
        elif x == "D":
            options = [("D", 1), ("I", 1), ("U", -1), ("X", -2)]
        elif left in "DX" or right in "DX":
            options = [("I", 1), ("U", -1), ("X", -1)]
        else:
            options = [("I", 1)]
        seq = [(u + v, a*b) for u, a in seq for v, b in options
               if not u or not BITS[u[-1]] & BITS[v]]
    return seq


def column(w):
    """Unscaled terms: translated output, signed multiplier, power of z."""
    d = degree(w)
    for u, a in expand(w):
        yield u.strip("I"), a, 0
    for u, a in expand(w.translate(SWAP)):
        sign = -1 if degree(u) % 2 else 1
        yield u.translate(SWAP).strip("I"), -sign*a, d
