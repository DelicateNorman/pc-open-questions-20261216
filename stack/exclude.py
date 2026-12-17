"""Sufficient test for a strict counterexample, using rational subdivision."""
import sys
from fractions import Fraction as Q
from itertools import combinations
from verify import objective, read_stack


def tighten(box):
    """Intersect each coordinate with the constraints imposed by the others."""
    lo, hi = map(sum, zip(*box))
    if lo > 1 or hi < 1:
        return None
    return [(max(x, 1-hi+y), min(y, 1-lo+x)) for x, y in box]


def estimates(box, gaps):
    """Bounds on alpha, upper S (or T), lower beta, on the two simplices."""
    low = high = upper = beta = 0
    for i, j in combinations(range(len(box)), 2):
        # Sum one arc, and use the complementary arc for tightening.
        arc, rest = gaps[i:j], gaps[j:]+gaps[:i]
        x = max(sum(l for l, h in arc), 1-sum(h for l, h in rest))
        y = min(sum(h for l, h in arc), 1-sum(l for l, h in rest))
        left, right = x*(1-x), y*(1-y)
        peak = Q(1, 4) if x <= Q(1, 2) <= y else max(left, right)
        low += box[i][0]*box[j][0]*min(left, right)
        high += box[i][1]*box[j][1]*peak
        upper += box[i][1]*box[j][1]*peak**2
        for k in range(j+1, len(box)):
            beta += (box[i][0]*box[j][0]*box[k][0]*x
                     * sum(l for l, h in gaps[j:k])
                     * sum(l for l, h in gaps[k:]+gaps[:i]))
    return low, high, upper, beta


def exclude(n, F, d, threshold, budget):
    """Prove J > threshold for all n pairs at F, or return inconclusive."""
    a = (1-F)/12
    stack = [[(Q(0), Q(1))]*(2*n)]
    count = 0
    while stack:
        if count >= budget:
            return False, count
        count += 1
        box = stack.pop()
        m, g = tighten(box[:n]), tighten(box[n:])
        if m is None or g is None:
            continue
        l, h, s, b = estimates(m, g)
        l2, h2, t, b2 = estimates(g, m[1:]+m[:1])
        if a < max(l, l2) or a > min(h, h2):
            continue
        if objective(a, min(a/4, s), min(a/4, t), max(b, b2), d) > threshold:
            continue
        box = m+g
        i = max(range(2*n), key=lambda i: box[i][1]-box[i][0])
        x, y = box[i]
        if x == y:
            return False, count
        mid = (x+y)/2
        for interval in [(x, mid), (mid, y)]:
            stack.append(box[:i]+[interval]+box[i+1:])
    return True, count


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: python3 exclude.py stack.json box_budget")
    h, d, data = read_stack(sys.argv[1])
    n = data["N"]
    if n < 3 or data["F"] == Q(1, n**2):
        raise SystemExit("outside the open intervals in the question")
    if len(h) <= 2*n:
        raise SystemExit("expected strictly more than the minimum number of layers")
    ok, count = exclude(n, data["F"], d, data["J"], int(sys.argv[2]))
    print("boxes examined:", count)
    if not ok:
        raise SystemExit("INCONCLUSIVE: no strict exclusion certified.")
    print("Verified strict counterexample to minimum-layer sufficiency.")
