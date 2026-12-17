"""Finite checks of the switching argument. Coordinates increase east and north."""
from itertools import combinations, product
from math import comb
from random import Random

from verify import edges, scores


def patterns(L):
    for x in range(L-1):
        for a,b,c,d in combinations(range(L-1),4):
            yield {(x+1,a,"N"),(x+1,b,"N"),(x,c,"N"),(x,d,"N")}


def shift(f,pos):
    i,j = pos
    return {(i+x,j+y,t) for x,y,t in f}


def best(m,f,L,macros,start=(0,0),end=None):
    # Longest path in the augmented acyclic graph in a prescribed rectangle.
    if end is None:
        end=(m,m)
    a,b=start
    u,v=end
    D={start:0}
    for x in range(a,u+1):
        for y in range(b,v+1):
            if (x,y)==start:
                continue
            z=max(D.get((x-1,y),-5)+int((x-1,y,"E") in f),
                  D.get((x,y-1),-5)+int((x,y-1,"N") in f))
            lo=(x-L+1,y-L+1)
            if lo in macros and lo in D:
                z=max(z,D[lo]+3)
            D[x,y]=z
    return D[end]


def test(m,L,f,z,pattern,macros):
    x,y=z
    inside=shift(edges(L-1),z)
    assert inside.isdisjoint(f) and z not in macros
    end=(x+L-1,y+L-1)
    before=best(m,f,L,macros)
    via=best(m,f,L,macros,end=z)+best(m,f,L,macros,start=end)
    assert via<=before
    g=f | shift(pattern,z)
    off=best(m,g,L,macros)
    on=best(m,g,L,macros|{z})
    assert before<=off<=before+2 and off<=on<=scores(m,g)[0]
    if via==before:
        assert (off,on)==(before+2,before+3)
    return via==before


if __name__=="__main__":
    count=0
    for L in range(5,15):
        cases=list(patterns(L))
        assert len(set(map(frozenset,cases)))==(L-1)*comb(L-1,4)
        for c in cases:
            assert scores(L-1,c)==(3,2)
            count+=1
    print(count,"distinct placements within sizes 5 to 14 (U=3,M=2)")

    # A compact mixed-orientation switch with the same two local values.
    c={(0,0,"E"),(1,0,"N"),(0,1,"N"),(0,2,"E")}
    assert scores(2,c)==(3,2)
    for z in ((0,0),(0,1)):
        out=sorted(set(edges(3))-shift(edges(2),z))
        ok=0
        for b in product((0,1),repeat=len(out)):
            ok+=test(3,3,{e for e,k in zip(out,b) if k},z,c,set())
        print("corner",z,"exterior cases",2**len(out),"eligible",ok)
        assert 0<ok<2**len(out)
    rng=Random(20261217)
    L=6
    m=3*L-1
    p=list(patterns(L))
    grid=list(product(range(0,m,L),repeat=2))
    inside=set().union(*(shift(edges(L-1),z) for z in grid))
    out=sorted(set(edges(m))-inside)
    hit=0
    for j in range(600):
        z=rng.choice(grid)
        f={e for e in out if rng.random()<0.18}
        macros=set()
        for w in grid:
            if w!=z and rng.random()<0.45:
                f.update(shift(rng.choice(p),w))
                macros.add(w)
        hit+=test(m,L,f,z,rng.choice(p),macros)
    print("multiple boxes: 600 cases,",hit,"eligible")
    assert 0<hit<600
