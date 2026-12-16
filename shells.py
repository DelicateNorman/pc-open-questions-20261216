"""Local tests of edge allocation. The small graph is not the infinite lattice."""
from itertools import product
from collections import Counter
from math import comb

def radius(x):return max(map(abs,x))
def neighbors(x):
    for i in range(3):
        for delta in (-1,1):
            yield tuple(t+delta*(k==i) for k,t in enumerate(x))

for m in range(1,12):
    S=[x for x in product(range(-m,m+1),repeat=3) if radius(x)==m]
    assert len(S)==24*m*m+2
    assert sum(radius(y)>m for x in S for y in neighbors(x))==6*(2*m+1)**2

def connects(edges,s,t):
    reach=set(s)
    while True:
        new=reach | {v for a,b in edges for u,v in ((a,b),(b,a)) if u in reach}
        if new==reach:return bool(reach&t)
        reach=new

o=(0,0,0)
axes=[(1,0,0),(0,1,0),(0,0,1)]
tips={tuple(t*2 for t in a) for a in axes}
middle=set(axes)|{(1,1,0),(0,1,1),(1,0,1)}
V=middle|tips|{o}
E=[(u,v) for u in V for v in neighbors(u) if v in V and u<v]
assert len(E)==12
c=Counter()
for mask in product((0,1),repeat=len(E)):
    opened=[uv for uv,b in zip(E,mask) if b]
    inner=[e for e in opened if o in e]
    ann=[e for e in opened if o not in e]
    A=connects(inner,{o},middle)
    B=connects(ann,middle,tips)
    hit=connects(opened,{o},tips)
    assert not hit or (A and B)
    k=sum(mask)
    c['joint',k]+=A and B
    c['hit',k]+=hit

# With k open bonds compare with inclusion-exclusion on 3 inward and
# 3 outward bonds, and with the 3 independent length-two straight arms.
for k in range(13):
    upper=comb(12,k)-2*comb(9,k)+comb(6,k)
    lower=sum((-1)**(i+1)*comb(3,i)*comb(12-2*i,k-2*i) for i in range(1,4) if 2*i<=k)
    assert lower<=c['hit',k]<=c['joint',k]==upper
assert c['hit',2]==3 and c['joint',2]==9
print('shell areas and outgoing edges OK through m=11')
print('12-edge subgraph, 4096 configurations, both crossings vs joined at k=2:',c['joint',2],c['hit',2])
