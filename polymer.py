"""Two exact checks in the 19-site ball. Exponents count both boundary steps."""
from collections import Counter, defaultdict
from itertools import product
from math import dist
from fractions import Fraction

O = (0, 0, 0)
N = (0, 0, 2)
E = (2, 0, 0)
S = (0, 0, -2)
sites = {p for p in product(range(-2,3), repeat=3) if 4*sum(x*x for x in p)<9}
assert len(sites)==19

def enumerate_paths(end):
    allowed = sites | {N, end}
    adj = {v:[w for w in allowed if dist(v,w)==1] for v in allowed}
    assert len(adj[N])==len(adj[end])==1
    counts = Counter()
    def visit(v, used):
        if v==end:
            counts[len(used)-1, O in used]+=1
            return
        for w in adj[v]:
            if w not in used:
                visit(w,used|{w})
    visit(N,{N})
    return counts

def transfer(src, delete):
    # Reverse walk between interior neighbours. Stop on first arrival.
    vertices = [v for v in product((-1,0,1),repeat=3)
                if 0 in v and not (delete and v==O)]
    start=vertices.index(tuple(t//2 for t in src))
    goal=vertices.index((0,0,1))
    adj = [[i for i,w in enumerate(vertices)
            if sum(abs(a-b) for a,b in zip(v,w))==1] for v in vertices]
    layer = {(start,1<<start):1}
    result=Counter()
    for length in range(2,len(vertices)+2):
        nxt=defaultdict(int)
        for (i,mask),count in layer.items():
            if i==goal:
                result[length]+=count
                continue
            for j in adj[i]:
                if not (mask>>j)&1:
                    nxt[j,mask | (1<<j)]+=count
        layer=nxt
    assert not layer
    return result

def audit(end):
    c=enumerate_paths(end)
    all_paths=transfer(end,False)
    miss=transfer(end,True)
    hit=all_paths-miss
    assert c == Counter({(k,b):v for b,d in [(True,hit),(False,miss)] for k,v in d.items()})
    assert all(k%2==0 for k,b in c)
    assert hit[4]==1 and miss[4]==(end==E)
    print(end, 'length: (hit, total)', {k:(hit[k],v) for k,v in all_paths.items()})
    z=Fraction(1,5) # arbitrary test fugacity; not z_c
    def val(d):return sum(v*z**k for k,v in d.items())
    return val(hit)/val(all_paths)

ratio=audit(E)/audit(S)
print('ratio at z=1/5, centre only:',ratio,float(ratio))
assert 8*ratio**2!=1
