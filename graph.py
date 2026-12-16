"""Check the binary test against amplitudes in the actual product bases.
All integers in the complex sums below are tiny and exactly represented.
"""
from fractions import Fraction
from itertools import combinations, product
from collections import Counter

def compatible(adj, mu):
    # Local pair (X exponent, Z exponent) = (x_i, (Ax)_i).
    return [x for x in range(1<<len(mu))
            if all(((x>>i)&1, (a&x).bit_count()%2) in [(0,0),axis[m]]
                   for i,(a,m) in enumerate(zip(adj,mu)))]

axis={'X':(1,0),'Y':(1,1),'Z':(0,1)}
def rejection(adj,mu):
    tests=compatible(adj,mu)
    return [any((x&w).bit_count()%2 for x in tests) for w in range(1<<len(adj))]

def direct(edges,mu):
    # Unnormalized graph state, transformed by the product of the
    # conjugate transposes of the X,Y,Z eigenbases. Z errors at X/Y
    # sites permute outcomes; at Z sites they only contribute a phase.
    amps=[(-1)**sum((b>>i)&(b>>j)&1 for i,j in edges) for b in range(1<<len(mu))]
    flips=0
    for i,m in enumerate(mu):
        if m=='Z':continue
        flips |= 1<<i
        for b in range(len(amps)):
            c=b^(1<<i)
            if b<c:
                v=amps[c]*(1 if m=='X' else -1j)
                amps[b],amps[c]=amps[b]+v,amps[b]-v
    supp={b for b,a in enumerate(amps) if a!=0}
    assert supp
    return [not any(b^(w&flips) in supp for b in supp) for w in range(len(amps))]

def gap(adj,protocol):
    if sum(protocol.values())!=1 or min(protocol.values())<0:raise ValueError
    outcomes=[rejection(adj,mu) for mu in protocol]
    return min(sum(p for p,r in zip(protocol.values(),row) if r) for row in list(zip(*outcomes))[1:])

tot=Counter()
for n in range(1,5):
    pairs=list(combinations(range(n),2))
    for chosen in product((0,1),repeat=len(pairs)):
        edges=[e for e,yes in zip(pairs,chosen) if yes]
        adj=[0]*n
        for i,j in edges:
            adj[i]|=1<<j
            adj[j]|=1<<i
        for mu in product(axis,repeat=n):
            assert rejection(adj,mu)==direct(edges,mu)
            tot[n]+=1
print('graph/setting pairs',tot,'syndromes incl. 0',sum(v*2**k for k,v in tot.items()))
edge=[2,1]
assert gap(edge,dict.fromkeys(('XZ','ZX','YY'),Fraction(1,3)))==Fraction(2,3)
assert gap(edge,dict.fromkeys(('XZ','ZX'),Fraction(1,2)))==Fraction(1,2)
assert gap(edge,dict.fromkeys(('XZ','ZX','XX'),Fraction(1,3)))==Fraction(1,3)
assert gap([0,0],{'XX':1})==1
assert gap([2,1,0],dict.fromkeys(('XZZ','ZXZ','YYZ'),Fraction(1,3)))==0
print('gap controls pass: 2/3, 1/2, 1/3, 1, 0')
