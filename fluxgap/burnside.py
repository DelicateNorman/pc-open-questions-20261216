"""Count binary alternating three-form orbits using rational canonical matrices."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def mul(f, g):
    y = 0
    while g:
        if g & 1:
            y ^= f
        g >>= 1
        f <<= 1
    return y


def irreducible(f):
    # f is monic and odd, so it suffices to test all monic odd small factors.
    for g in range(3, 1 << ((f.bit_length() - 1) // 2 + 1), 2):
        r = f
        while r.bit_length() >= g.bit_length():
            r ^= g << (r.bit_length() - g.bit_length())
        if not r:
            return False
    return True


def types(n):
    blocks = []
    for f in range(3, 1 << (n + 1), 2):
        if not irreducible(f):
            continue
        d = f.bit_length() - 1
        power = 1
        for k in range(1, n // d + 1):
            power = mul(power, f)
            blocks.append((d * k, f, k, power))
    blocks.sort()

    def assemble(left, start):
        if not left:
            yield ()
            return
        for i in range(start, len(blocks)):
            b = blocks[i]
            if b[0] > left:
                break
            for tail in assemble(left - b[0], i):
                yield (b,) + tail

    yield from assemble(n, 0)


def matrix(blocks):
    columns = []
    for size, _, _, power in blocks:
        start = len(columns)
        columns.extend(1 << (start + j) for j in range(1, size))
        columns.append((power ^ (1 << size)) << start)
    return columns


def centralizer(blocks):
    z = Fraction(1)
    for f in {b[1] for b in blocks}:
        d = f.bit_length() - 1
        parts = [k for _, t, k, _ in blocks if t == f]
        z *= 1 << (d * sum(min(a, b) for a in parts for b in parts))
        for m in Counter(parts).values():
            for j in range(1, m + 1):
                z *= 1 - Fraction(1, 1 << (j * d))
    assert z.denominator == 1
    return int(z)


def fixed_dimension(columns):
    triples = list(combinations(range(len(columns)), 3))
    bit = {e: 1 << i for i, e in enumerate(triples)}
    support = [[i for i in range(len(columns)) if x >> i & 1] for x in columns]
    piv = {}
    for ijk in triples:
        v = bit[ijk]
        for image in product(*(support[i] for i in ijk)):
            v ^= bit.get(tuple(sorted(image)), 0)
        while v:
            i = v.bit_length()
            if i not in piv:
                piv[i] = v
                break
            v ^= piv[i]
    return len(bit) - len(piv)


def count(n):
    sizes = Fraction()
    total = Fraction()
    number = 0
    for blocks in types(n):
        p = Fraction(1, centralizer(blocks))
        sizes += p
        total += p * (1 << fixed_dimension(matrix(blocks)))
        number += 1
    assert sizes == 1 and total.denominator == 1
    print(n, number, "classes;", int(total), "orbits including zero")
    return int(total)


if __name__ == "__main__":
    for n in range(3, 10):
        count(n)
