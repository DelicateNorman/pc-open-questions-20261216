"""Independent exact projection moments via permutation invariant tensors."""

from fractions import Fraction as F
from itertools import permutations, product
from functools import cache


def dot(a, b):
    return sum(v * b.get(k, 0) for k, v in a.items())


@cache
def bases(n):
    words = list(product([0, 1], repeat=n))
    vectors = []
    for perm in permutations(range(n)):
        vec = {(u, tuple(u[j] for j in perm)): F(1) for u in words}
        for b, norm in vectors:
            scale = dot(vec, b) / norm
            if scale:
                for k, v in b.items():
                    vec[k] = vec.get(k, 0) - scale * v
        vec = {k: v for k, v in vec.items() if v}
        if vec:
            vectors.append((vec, dot(vec, vec)))
    assert len(vectors) == [1, 1, 2, 5, 14][n]
    return vectors


@cache
def twirl(u, v):
    if len(u) != len(v):
        return []
    out = {}
    for b, norm in bases(len(u)):
        if (u, v) not in b:
            continue
        for k, x in b.items():
            out[k] = out.get(k, 0) + b[u, v] * x / norm
    return [(s, t, c) for (s, t), c in out.items() if c]


@cache
def project(word, remaining):
    if not word:
        return F(1)
    if remaining == 0:
        return F(all(i == j and i <= 0 for i, j in word))
    left, right = zip(*word)
    # The first layer has left endpoints odd, the final even.
    gates = {}
    for which, sites in enumerate((left, right)):
        for i, x in enumerate(sites):
            anchor = x - ((x + remaining + 1) % 2)
            gates.setdefault(anchor, [[], []])[which].append(i)
    terms = [
        twirl(tuple(left[j] - x for j in a), tuple(right[j] - x for j in b))
        for x, (a, b) in gates.items()
    ]
    acc = F(0)
    for choice in product(*terms):
        src, r = list(left), list(right)
        weight = F(1)
        for (x, (a, b)), (s, t, c) in zip(gates.items(), choice):
            for i, y in zip(a, s):
                src[i] = x + y
            for j, y in zip(b, t):
                r[j] = x + y
            weight *= c
        pairs = []
        for i, j in zip(src, r):
            if min(i, j) < 2 - remaining or max(i, j) > remaining - 1:
                if i != j or i > 0:
                    break
            else:
                pairs.append((i, j))
        else:
            acc += weight * project(tuple(sorted(pairs)), remaining - 1)
    return acc


def moments(d):
    n = 2 * d
    sites = range(1 - n, n + 1)

    # A = sum_i (p_i - p_i^2). Compute A^2 and the phase contribution.
    def power(i, b):
        return ((i, i),) * b

    a = sum((-1) ** (b + 1) * project(power(i, b), n) for i in sites for b in (1, 2))
    aa = sum(
        (-1) ** (b + c) * project(power(i, b) + power(j, c), n)
        for i, j in product(sites, repeat=2)
        for b, c in product((1, 2), repeat=2)
    )
    phase = sum(
        project(((i, j), (j, i)) * 2, n) for i, j in product(sites, repeat=2) if i != j
    )
    return a, aa - a * a, phase, aa - a * a + phase


if __name__ == "__main__":
    for d in range(1, 4):
        print(d, *moments(d), flush=True)
