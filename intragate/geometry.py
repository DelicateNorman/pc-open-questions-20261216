"""Finite consistency checks for incidence, metric and edge capacities."""
from strip import build,outside,shortest,cut_by_flow
from collections import Counter
from fractions import Fraction as F
from exact import bridge

def audit(L,T,edges,c):
    g=sum(k=='bridge' for *_,k in edges)
    assert len(edges)==3*g
    assert len({i for _,_,a,b,_ in edges for i in [a,b]})==g+1
    # Every individual interior spin flip must be a dual even subgraph.
    parity=Counter()
    mixed=Counter()
    seen=set()
    for u,v,a,b,k in edges:
        for i in (u,v):
            if i[0]=='top':
                if i[1]<=L//2:
                    mixed.update([a,b])
            else:
                parity.update([(i,a),(i,b)])
        if outside not in (a,b):
            assert (abs(a[0]-b[0]),abs(a[1]-b[1]))==((2,0) if k=='bridge' else (1,1))
            assert k!='bridge' or a[1]<T
            e=tuple(sorted((a,b)))
            assert e not in seen
            seen.add(e)
        else:
            for r in (a,b):
                assert r==outside or r[1]==1 or min(r[0],L-r[0])<=2
    assert all(v%2==0 for v in parity.values())
    assert {p for p,v in mixed.items() if v%2}==({c} ^ {outside})
    assert c==(L//2,T-(L//2)%2)
    assert cut_by_flow(edges,L)==shortest(edges,c)==L//4+1

for D in [2,3]:
    p,s=bridge(D)
    y=F(p-s,p+s)
    x=F(D-1,D+1)
    w,z=F(1,D),F(s,p)
    assert y==x*F(D**2+1,D**2-1)**2
    margin=1+w*w*z-2*w-z-w*w-2*w*z
    print('D',D,'H',F(p,s),'path factor',x*(1+2*y),'torus margin',margin)
    if D==2:
        a=x*(1+2*y)
        assert a==F(77,81) and x*a**73/(1-a)<F(1,4)
    else:
        assert margin==F(16,513)
        assert 1+w**3-3*w-3*w*w<0 # wrong if the internal ratio is set to D
for L in range(2,82,2):
    T=2*L
    edges,c=build(L,T)
    audit(L,T,edges,c)
print('checked parity, triangle edges, dual shortest path and independent flow, L=2,4,...,80')
