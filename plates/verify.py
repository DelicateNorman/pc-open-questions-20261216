"""Exact local identities and finite geometry checks; Python 3.12, assertions on."""
from fractions import Fraction as F
from itertools import combinations, product

def box():
    # Enumerate subsets, not the recurrence for the number of box tilings.
    sites=set(product(range(4),range(2),range(2)))
    faces=[frozenset(p for p in sites if p[k]==i and p[(k+1)%3] in (j,j+1)
                     and p[(k+2)%3] in (l,l+1))
           for k in range(3) for i,j,l in product(range(4),range(4),range(4))]
    faces={f for f in faces if len(f)==4}
    assert len(faces)==16
    hist={}
    for pieces in combinations(faces,4):
        if set().union(*pieces)!=sites:
            continue
        t=sum(len({p[0]//2 for p in f})>1 for f in pieces)
        hist[t]=hist.get(t,0)+1
    assert hist=={0:9,2:2} and 9*hist[2]-2*hist[0]==0
    print('open box, by number of crossing plates:',sorted(hist.items()))

def colors(n):
    # Cycles on the coarse lattice. Last edge has a third color if n is odd.
    seen=set()
    for k in range(3):
        for color in range(3):
            used=set()
            for u in product(range(n),repeat=3):
                if (2 if n%2 and u[k]==n-1 else u[k]%2)!=color:
                    continue
                v=list(u)
                v[k]=(v[k]+1)%n
                e=frozenset([u,tuple(v)])
                assert len(e)==2 and not used&e and e not in seen
                used.update(e)
                seen.add(e)
    assert len(seen)==3*n**3

def constants():
    # Charge one unit per affected cell and at least half a shared edge to each.
    # At balance, J / G = 2/9 for crossed vs clean pairs.
    # D >= 2 J and G >= 3 N - 11 D/2 imply D >= 12 N/31.
    ratio=F(2,9)
    critical=6*ratio/(1+11*ratio)
    assert critical==F(12,31)
    assert 9*critical/2-2*(3-11*critical/2)==0
    assert (F(1,2)-critical/4)/3==F(25,186)
    assert (F(31,2)/9/11)**2*4==F(31,99)**2
    print('critical fraction',critical,'component geometric mean',F(25,186))

if __name__=='__main__':
    box()
    for n in range(3,12):
        colors(n)
    print('coarse edge partitions checked: side 3 to 11')
    constants()
