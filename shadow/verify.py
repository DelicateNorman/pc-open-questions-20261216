"""All-k integer check of the single-axis loss spectrum in local.md.
Standard library, Python 3.12; assertions must be enabled."""
from itertools import product
from collections import Counter

def sign(a,b):
    return -1 if a and b and a!=b else 1

def shift(k,v):
    # labels I,X,Z,Y = 0,1,2,3. X bit is low.
    return (v>>1)^((k&1)*(v&1))^((v&1)<<1)

def expansion(k):
    """Coefficients and bases for eight times the loss."""
    for parity,t,h,d in product(range(4),range(4),range(2),range(2)):
        w=shift(k,parity)
        b=[]
        for a in range(4):
            u=t^(a*h)
            x=w^(a*d)
            b.append(sign(a*h,w)*(4*(u==0)-1+2*(x!=0)*sign(u,x)))
        assert set(map(abs,b))<={1,3,5}
        yield sign(parity,t)*(-1)**(h+d),tuple(b)

def extremal(n,k):
    if n[0] in (k-1,k):
        return 'zero'
    for a in range(1,4):
        w=shift(k,a)
        if n[w]==k-1 and n[w^a]==1:
            return 'zero'
    if k%2:
        if n[0]==k-2 and max(n[1:])==1:
            return 'min'
    elif n[3]==k:
        return 'min'
    return 'other'

def multiples(k,kind):
    """Subtract the proposed minimum on all but the zero classes.
    Return 1800 times the difference as a sum of integer products."""
    result=[(225*a,b) for a,b in expansion(k)]
    if kind!='zero':
        nums=(-72,400,-16200) if k%2 else (0,-1800,1800)
        result.extend((a,(z,)*4) for a,z in zip(nums,(5,3,1)))
    return result

def proof(L=10):
    assert L>=10 and L%2==0
    counts=Counter()
    terms={(j,k):multiples(j,k) for j in (0,1) for k in ('zero','min','other')}
    for n in product(range(L+2),repeat=4):
        k=sum(n)
        if k<7:
            continue
        tag=extremal(n,k)
        large=tuple(i for i,x in enumerate(n) if x>=L)
        lo=0
        grouped=Counter()
        for a,b in terms[k%2,tag]:
            v=a
            for x,r in zip(b,n):
                v*=x**r
            if tag=='other':
                # Divide out 5^(2u) on each unbounded coordinate.
                # A negative term is worst at u=0; a positive term
                # survives in the lower bound only for constant ratios.
                if v<0 or all(abs(b[i])==5 for i in large):
                    lo+=v
            else:
                grouped[tuple(abs(b[i]) for i in large)]+=v
        if tag=='other':
            assert lo>0,(n,lo)
        else:
            assert all(x==0 for x in grouped.values()),(n,grouped)
        counts[('tail' if large else 'finite',tag)]+=1
    print('integer boxes:',sorted(counts.items()))
    print('total',sum(counts.values()))

def axis_loss(n):
    from math import prod
    x=sum(a*prod(z**r for z,r in zip(b,n)) for a,b in expansion(sum(n)))
    assert x%8==0
    return x//8

if __name__=='__main__':
    proof()
    for k in range(7,13):
        n=(k-2,1,1,0) if k%2 else (0,0,0,k)
        print(k,'minimum',axis_loss(n))
