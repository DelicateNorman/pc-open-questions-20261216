"""Independent small finite checks, not a solution of the classification."""
from itertools import combinations,product
from math import prod
from verify import lags, mul, adj


def pairs(x,y):
    return sum(((x>>j)&1)*((y>>(j^4))&1) for j in range(8))%2


def rowspaces():
    for pivots in combinations(range(8),4):
        free=[(j,c) for j,p in enumerate(pivots)
              for c in range(p+1,8) if c not in pivots]
        for bits in range(2**len(free)):
            rows=[1<<p for p in pivots]
            for i,(j,c) in enumerate(free):
                rows[j]|=((bits>>i)&1)<<c
            if any(pairs(rows[i],rows[j]) for i,j in combinations(range(4),2)):
                continue
            yield frozenset(a^b^c^d for a,b,c,d in product(*[(0,x) for x in rows]))


def action(p,x):
    # Computational action, returning a new index and an exponent mod 2 for the sign.
    return x^(p%16),sum((p>>(i+4)&1)*(x>>i&1) for i in range(4))%2


def paulis():
    for p in range(256):
        for q in range(256):
            ((label,k),sign),=mul({(p,0):1},{(q,0):1},4).items()
            assert k==0
            for x in (0,1,2,4,8,15):
                y,b=action(q,x)
                z,a=action(p,y)
                r,c=action(label,x)
                assert z==r and (-1)**(a+b+c)==sign
        for t in range(4):
            op={(p,t):1}
            assert mul(op,adj(op,4),4)=={(0,0):1}

if __name__=="__main__":
    explicit=set(rowspaces())
    assert len(explicit)==prod(1+2**i for i in range(1,5))
    assert explicit==set(lags())
    paulis()
    print("RREF equals span search:",len(explicit),"spaces; 65536 Pauli products and 1024 adjoint checks")
