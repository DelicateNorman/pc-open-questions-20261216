"""Independent primal cut census and unit-capacity max flows."""
from collections import Counter, defaultdict, deque
from itertools import product
import json
from pathlib import Path
from random import Random

from verify import check, edges, scores


def network(n):
    points = set(product(range(n),repeat=2))
    sink = {p for p in points if max(p)==n-1}
    src = {p for p in points-sink if min(p)==0}
    arcs = []
    for x,y in sorted(points-sink):
        for a,b in ((x+1,y),(x,y+1)):
            if (a,b) not in src:
                arcs.append(((x,y),(a,b)))
    return src,sink,points-src-sink,arcs


def dual(n,e):
    (x,y),(u,v) = e
    if x==u:
        return None if x==0 else (x-1,n-1-v,"E")
    return None if y==0 else (x,n-2-y,"N")


def all_cuts(n):
    src,sink,interior,arcs = network(n)
    cuts = []
    for bits in product((0,1),repeat=len(interior)):
        side = src | {v for v,b in zip(interior,bits) if b}
        out = sum(1<<j for j,(a,b) in enumerate(arcs) if a in side and b not in side)
        back = sum(1 for a,b in arcs if a not in side and b in side)
        assert out.bit_count()-back==2*n-2
        cuts.append((out,back))
    hist = Counter()
    for mask in range(1<<len(arcs)):
        u = max((mask & cut).bit_count()-back for cut,back in cuts)
        m = max((mask & cut).bit_count() for cut,back in cuts if not back)
        f = [dual(n,e) for j,e in enumerate(arcs) if mask >> j & 1]
        end = f.count(None)
        assert scores(n-2,set(f)-{None}) == (u-end,m-end)
        if u>m:
            hist[mask.bit_count(),u-m]+=1
    print("n",n,"colorings",1<<len(arcs),"strict",sum(hist.values()))
    print("by (closed, difference)",sorted(hist.items()))
    return hist


def flow(n,marks,ends):
    src,sink,_,arcs = network(n)
    assert {dual(n,e) for e in arcs} == set(edges(n-2)) | {None}
    # Contract each entire boundary to one point. Residual capacities
    # are integer counters, so parallel boundary arcs are allowed.
    g = defaultdict(Counter)
    for e in arcs:
        z = dual(n,e)
        if z in marks or (z is None and ends[(e[0][0]==0)]):
            continue
        a,b = e
        g[0 if a in src else a][1 if b in sink else b]+=1
    val = 0
    while True:
        prev = {0:None}
        q = deque([0])
        while q and 1 not in prev:
            a = q.popleft()
            for b,k in g[a].items():
                if k and b not in prev:
                    prev[b]=a
                    q.append(b)
        if 1 not in prev:
            return val
        val+=1
        b=1
        while b!=0:
            a=prev[b]
            g[a][b]-=1
            g[b][a]+=1
            b=a


def compare(m,f):
    u,_ = scores(m,f)
    for ends in product((0,1),repeat=2):
        assert u+sum(ends)+flow(m+2,f,ends)==2*m+2


if __name__ == "__main__":
    assert not all_cuts(3)
    assert sum(all_cuts(4).values()) == 480
    data = json.loads(Path(__file__).with_name('sample.json').read_text())
    check(data)
    compare(data["side"],set(map(tuple,data["marked"])))
    rng = Random(20385)
    count=1
    for m in (1,2,3,6,9,13):
        for p in (0,0.1,0.3,0.5,0.9,1):
            for j in range(4):
                f = {e for e in edges(m) if rng.random()<p}
                compare(m,f)
                count+=1
    print(count*4,"primal flow checks including all boundary choices")
