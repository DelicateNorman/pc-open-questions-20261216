"""Finite geometry diagnostics independent of the asymptotic dynamics."""
from fractions import Fraction as Q
from itertools import product
from verify import larger


def windows(n,r):
    # Enumerate all sites which could have the maximal priority.
    union=set()
    common=None
    for x,y in product(range(n),repeat=2):
        w=set(product(range(x-r,x+r+1),range(y-r,y+r+1)))
        union.update(w)
        common=w if common is None else common&w
    return Q(len(common),len(union))


def rows(L,width):
    # Directly count positions of the lower left corner relative to the origin.
    count=0
    for x,y in product(range(L),repeat=2):
        if y<width and all(x+i<L for i in range(3*L//4)):
            count+=1
    return Q(count,L**2)


def interior(n,w,b):
    # Integral lattice erosion, using distances to an explicit set of sites.
    kept=set(product(range(4*w,n-4*w-1),repeat=2))
    for _ in range(b):
        kept={(x,y) for x,y in kept if all(
            (x+i,y+j) in kept for i,j in product((-1,0,1),repeat=2))}
    return len(kept)


def rank_test():
    # Enumerate all relative orderings of seven priorities for three
    # overlapping one-dimensional search intervals of length five.
    from itertools import permutations
    cnt=0
    for order in permutations(range(7)):
        winner=[max(range(x,x+5),key=order.__getitem__) for x in range(3)]
        cnt+=len(set(winner))==1
    assert cnt==2160

if __name__=="__main__":
    rank_test()
    counts=[0,0,0]
    for k in range(1,4):
        L=2**k
        for j in range(k+1):
            n=2**j
            assert windows(n,4*L)==larger(L,n)
            counts[0]+=1
    for L in (4,8,16,32,64):
        for w in range(1,L+1):
            assert rows(L,w)==Q(L-3*L//4+1,L)*Q(w,L)
            counts[1]+=1
    for n,w,b in product((4,8,16,32,64),range(1,6),range(6)):
        assert interior(n,w,b)==max(0,n-8*w-1-2*b)**2
        counts[2]+=1
    print("5040 rank orders; window counts, row offsets, erosions:", counts)
