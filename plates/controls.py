"""Direct geometry checks on explicitly constructed tilings."""
from itertools import product
from collections import Counter
from random import Random

def shift(p,k,L):
    return tuple((x+(i==k))%L for i,x in enumerate(p))

def sites(p,k,L):
    a,b=(i for i in range(3) if i!=k)
    u=shift(p,a,L)
    return frozenset((p,u,shift(p,b,L),shift(u,b,L)))

def audit(P,L):
    n=L//2
    N=n**3
    faces={t:sites(*t,L) for t in P}
    if len(faces)!=2*N or len(set().union(*faces.values()))!=L**3:
        raise ValueError("not a full packing")
    raw=[sum((-1)**p[i] for p,k in P) for i in range(3)]
    best=None
    for r in product(range(2),repeat=3):
        def cell(p):
            return tuple(((x-y)%L)//2 for x,y in zip(p,r))
        adj={u:set() for u in product(range(n),repeat=3)}
        B=0
        for f in faces.values():
            s={cell(p) for p in f}
            B+={1:0,2:1,4:2}[len(s)]
            for u in s:
                adj[u].update(s-{u})
        D=sum(bool(a) for a in adj.values())
        G=J=T=0
        for u in adj:
            for i in range(3):
                v=shift(u,i,n)
                G+=not (adj[u] or adj[v])
                J+=adj[u]=={v} and adj[v]=={u}
                T+=bool(adj[u] and adj[v])
        signed=sum(a*(-1)**b for a,b in zip(raw,r))
        assert signed==4*N-2*B
        best=B if best is None else min(best,B)
        assert min(B-D,D-2*J,2*T-D)>=0
        assert 31*B-12*N-2*(9*J-2*G)==31*(B-D)+9*(D-2*J)+2*(2*T-D)
    assert sum(map(abs,raw))==4*N-2*best
    return tuple(raw)

def pair(p,k,L):
    return {(p,k),(shift(p,k,L),k)}

def grid(L,normal):
    return set().union(*(pair(p,normal(p),L)
                         for p in product(range(0,L,2),repeat=3)))

rng=Random(314159)
for L in (6,8,10):
    P=grid(L,lambda p:0)
    r=audit(P,L)
    assert r==(0,L**3//4,L**3//4)
    if L==6:
        assert audit(grid(L,lambda p:p[0]//2),L)==(36,36,36)
    for bad in (set(sorted(P)[1:]),(P-{sorted(P)[0]})|{((1,1,1),2)}):
        try:
            audit(bad,L)
        except ValueError:
            continue
        raise AssertionError("bad packing accepted")
    # Force a flip across the periodic seam before the random checks.
    q=(L-1,0,0)
    P.difference_update(pair(q,0,L))
    P.update(pair(q,2,L))
    audit(P,L)
    for _ in range(24):
        opts=[(p,k) for p,k in sorted(P) if (shift(p,k,L),k) in P]
        p,k=rng.choice(opts)
        P.difference_update(pair(p,k,L))
        P.update(pair(p,(k+rng.choice([1,2]))%3,L))
        audit(P,L)
    print('side',L,'seam and 24 flips, all eight signs; two invalid tilings rejected')
