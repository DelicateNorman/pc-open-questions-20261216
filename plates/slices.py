"""Second count: a transfer calculation using only a 4 by 4 plane."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import sys

def bit(i,j):
    return 1 << (4*(j%4)+(i%4))

def tilings(shapes):
    # Map from covered subset to anchor imbalances, with multiplicities.
    d = {0:Counter({(0,0):1})}
    for i,j,shape in product(range(4),range(4),shapes):
        t = sum(bit(i+x,j+y) for x,y in shape)
        for m in list(d):
            if m&t:
                continue
            v = d.setdefault(m|t,Counter())
            for (x,y),c in d[m].items():
                v[x+(-1)**i,y+(-1)**j] += c
    return d

D=tilings([[(0,0),(0,1)],[(0,0),(1,0)]])
H=tilings([list(product(range(2),repeat=2))])
# Seam masks b at height z describe plates bridging z and z+1.
# A mask pair a,b is possible if the rest supports horizontal squares.
layers=defaultdict(list)
for a in D:
    for h in H:
        b=65535^a^h
        if not (a&h) and b in D:
            layers[a].append((b,h))
print('seam masks, horizontal masks, transitions',len(D),len(H),sum(map(len,layers.values())))

def step(b,h):
    p=Counter()
    z=b.bit_count()//2+h.bit_count()//4
    for (x,y),m in D[b].items():
        for (u,v),n in H[h].items():
            p[x+u,y+v,z]+=m*n
    return p

T={(a,b):step(b,h) for a in layers for b,h in layers[a]}
# Consider all 2-layer paths, then close the torus by a second path.
P=defaultdict(Counter)
for a in layers:
    for b,_ in layers[a]:
        for c,_ in layers[b]:
            q=P[a,c]
            for (x,y,z),m in T[a,b].items():
                for (u,v,w),n in T[b,c].items():
                    q[x+u,y+v,z-w]+=m*n
print('two-layer entries',len(P))
hist=Counter()
for (a,c),q in P.items():
    for (x,y,z),m in q.items():
        for (u,v,w),n in P[c,a].items():
            hist[tuple(sorted([abs(x+u),abs(y+v),abs(z+w)]))]+=m*n
if sys.argv[1:]:
    tab={}
    with open(sys.argv[1]) as f:
        for line in f:
            x,y,z,c=map(int,line.split())
            assert 0<=x<=y<=z<=16 and c>0 and (x,y,z) not in tab
            tab[x,y,z]=c
    assert dict(hist)==tab
    print('all',len(hist),'bins agree')
count=sum(hist.values())
p=Fraction(sum((x*y*z)**2*n for (x,y,z),n in hist.items()),64**6*count)
print('Z, E[(lx ly lz)^2], 729 times this value', count,p,729*p)
