"""Cross-check finite response by building orders one site at a time (decimal diagnostic)."""

from decimal import Decimal as D, getcontext
from itertools import product


def check(L, cutoff, lo):
    sites = list(product(range(L), repeat=2))
    neighbors = {
        v: [u for u in sites if sum((x - y) ** 2 for x, y in zip(u, v)) == 1]
        for v in sites
    }
    bonds = [(v, u) for v in sites for u in neighbors[v] if v < u]
    root = [D(i).sqrt() for i in range(L * L)]
    found = []

    def visit(order, cost):
        # Every unfinished edge costs at least 1. If one label is
        # assigned, the other cannot precede the next unused position.
        n = len(order)
        if (
            cost
            + sum(
                root[n - order[v]]
                if v in order
                else root[n - order[u]]
                if u in order
                else D(1)
                for v, u in bonds
                if v not in order or u not in order
            )
            > cutoff
        ):
            return
        if n == L * L:
            found.append([root[abs(order[u] - order[v])] for v, u in bonds])
            return
        for v in sites:
            if v not in order:
                visit(
                    order | {v: n},
                    cost + sum(root[n - order[u]] for u in neighbors[v] if u in order),
                )

    visit({}, D(0))
    assert len(found) == 8
    clean = min(map(sum, found))
    assert 201 * clean < 199 * cutoff
    for denominator in (200, 1000):
        cost = D(0)
        for signs in product([-1, 1], repeat=len(bonds)):
            cost += min(
                sum((denominator + sign) * c for sign, c in zip(signs, x))
                for x in found
            )
        ratio = denominator - cost / 2 ** len(bonds) / clean
        assert lo < ratio * 10**10 < lo + 1
        print(L, "at 1/", denominator, "slope", round(ratio, 22))


if __name__ == "__main__":
    getcontext().prec = 60
    check(2, D("4.8"), 1353629710)
    check(3, D("16.15"), 1216739856)
