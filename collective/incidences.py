"""Probe the pair lemma with general binary labels, including linear dependencies."""

from itertools import combinations, product


def rank(vs):
    pivots = {}
    for a in vs:
        while a:
            j = a.bit_length() - 1
            if j not in pivots:
                pivots[j] = a
                break
            a ^= pivots[j]
    return len(pivots)


def check(n, k):
    q = 4**n

    def anti(x, y):
        return (
            sum(
                ((x >> (2 * j)) & 1) * ((y >> (2 * j + 1)) & 1)
                + ((y >> (2 * j)) & 1) * ((x >> (2 * j + 1)) & 1)
                for j in range(n)
            )
            % 2
        )

    def commute(a, b):
        return sum(anti(x, y) for x, y in zip(a, b)) % 2 == 0

    # Arbitrary unequal weights; after division by their sum these can
    # all be realized at once by I + sum c_v P_v, divided by 2^n.
    weight = [0] + [(7 * j + 1) % 17 + 1 for j in range(1, q)]
    one = max(
        sum(weight[j] for j in s)
        for s in combinations(range(1, q), n)
        if rank(s) == n and all(not anti(a, b) for a, b in combinations(s, 2))
    )
    edges = [e for e in product(range(q), repeat=k) if e.count(0) == k - 2]
    masks = [sum(u << (2 * n * j) for j, u in enumerate(e)) for e in edges]
    adj = [
        {j for j, b in enumerate(edges) if j != i and commute(a, b)}
        for i, a in enumerate(edges)
    ]
    # Each support-two family with at least one term can be sent to one
    # containing (1,1,0,...) by relabeling copies and local Clifford changes.
    seed = edges.index((1, 1) + (0,) * (k - 2))
    totals = [0, 0, 0]

    def explore(chosen, allowed):
        seen = {}
        for j in chosen:
            (a, b) = tuple((i, u) for i, u in enumerate(edges[j]) if u)
            seen.setdefault(a, []).append(b)
            seen.setdefault(b, []).append(a)
        center = {
            v for v in seen if all(w[0] != v[0] or not anti(v[1], w[1]) for w in seen)
        }
        score = 0
        for i, u in seen:
            near = seen[i, u]
            assert all((x in center) == ((i, u) in center) for x in near)
            if (i, u) in center:
                score += weight[u] * sum(weight[w] for j, w in near)
                continue
            js, vs = zip(*near)
            assert len(set(js)) == 1 and rank(vs) == len(vs)
            assert all(not anti(s, t) for s, t in combinations(vs, 2))
            assert sum(weight[v] for v in vs) <= one
        assert score <= 2 * k * one * sum(weight)
        totals[0] += 1
        totals[1] += int(bool(center))
        totals[2] += int(
            any(
                rank([w for j, w in near]) < len(near)
                and len({j for j, w in near}) == 1
                for near in seen.values()
            )
        )
        if len(chosen) == n * k:
            return
        while allowed:
            i = allowed.pop()
            ext = chosen + [i]
            if rank([masks[j] for j in ext]) == len(ext):
                explore(ext, allowed & adj[i])

    explore([seed], set(adj[seed]))
    print(n, k, "frames/central/dependent", *totals, flush=True)
    if n >= 2:
        assert totals[-1] > 0


if __name__ == "__main__":
    for n, k in ((1, 3), (1, 4), (2, 2)):
        check(n, k)
