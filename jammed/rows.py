"""Independent integer verification from rows.cpp. Read its output on stdin."""
from pathlib import Path
import sys


def pack(x):
    cells = [i for i in range(42) if i//7 in (0, 5) or i%7 in (0, 6)]
    assert x == sum(x & (1 << i) for i in cells)
    return sum(((x >> v) & 1) << j for j, v in enumerate(cells))


def read(f):
    m, k = map(int, next(f).split())
    assert (m, k) == (29767, 47462)
    n, t = [0]*k, [0]*k
    for _ in range(k):
        j, _, _, c, o = map(int, next(f).split())
        assert n[j] == 0 and c > 0
        n[j], t[j] = c, o
    assert sum(n) == 4208078
    keys = [None]*m
    for _ in range(m):
        j, x, y = map(int, next(f).split())
        keys[j] = (pack(x), pack(y))
    assert len(set(keys)) == m
    triples = [tuple(map(int, line.split())) for line in f]
    return n, t, keys, triples


def audit(n, t, keys, triples, table):
    assert table.keys() <= set(keys)
    vals = [table.get(key, (0, 0)) for key in keys]
    lo = [100000*o-49*31790*c for o, c in zip(t,n)]
    hi = [49*33110*c-100000*o for o, c in zip(t,n)]
    for i, j, v in triples:
        lo[j] += 49*v*vals[i][0]
        hi[j] += 49*v*vals[i][1]
    assert min(lo)>0 and min(hi)>0
    print("states", sum(n), "symmetry classes", len(n), "strip keys", len(keys))
    print("minimum slacks", min(lo), min(hi), "maximum class size", max(n))
    print("certified both strict inequalities with integer arithmetic")


if __name__ == "__main__":
    table = {}
    for row in Path(__file__).with_name("cuts.txt").read_text().splitlines():
        x, y, a, b = map(int, row.split())
        assert (x, y) not in table and max(abs(a), abs(b)) <= 30000
        table[x, y] = a, b
    audit(*read(sys.stdin), table)
