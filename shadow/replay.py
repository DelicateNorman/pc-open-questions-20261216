"""Check the same all-k result via path sums and forward differences."""
from itertools import product
from collections import Counter

def anticommutes(p,q):
    return ((p&1)*(q>>1)) ^ ((q&1)*(p>>1))

def image_after_rotations(label,k):
    # Input generator supported once. Do the two transvections in sequence.
    v=[label]+[0]*(k-1)
    for z in (2,1):
        if sum(anticommutes(x,z) for x in v)%2:
            v=[x^z for x in v]
    return tuple(v.count(j) for j in range(4))

def table(L):
    # For each assumed common shift, keep the XOR of the inputs
    # (low two bits) and the commutation bit (high bit).
    indices=list(product(range(L+6),repeat=4))
    out=dict.fromkeys(indices,0)
    for shift in range(4):
        for toggle in (0,1):
            rules=[]
            for a in range(4):
                row=[]
                for p in (1,2,3):
                    q=p^shift
                    delta=p+4*anticommutes(q,a)
                    row.append((delta,3 if q==toggle*a else 1))
                rules.append(row)
            T={indices[0]:(1,0,0,0,0,0,0,0)}
            for n in indices[1:]:
                a=next(i for i,x in enumerate(n) if x)
                prev=list(n)
                prev[a]-=1
                old=T[tuple(prev)]
                new=[0]*8
                for step,factor in rules[a]:
                    for state in range(8):
                        new[state]+=factor*old[state^step]
                T[n]=new
                # Undo X then Z to recover the required input parity.
                first=shift>>1
                second=(shift&1)^((sum(n)%2)*first)
                out[n]+=(1-2*toggle)*new[first+2*second+4]
    return out

def check(L=8):
    loss=table(L)
    flat={}
    tests=Counter()
    for n in product(range(L+2),repeat=4):
        k=sum(n)
        if k<7:
            continue
        if k not in flat:
            flat[k]={image_after_rotations(j,k) for j in (1,2,3)}
        stationary=n[0]>=k-1 or n in flat[k]
        sharp=(n[3]==k if k%2==0 else n[0]==k-2 and n[1:].count(1)==2)
        def residual(m):
            r=sum(m)
            gap=5**(r-2)-2*3**(r-2)+9 if r%2 else 3**r-1
            return loss[m]-(0 if stationary else gap)
        # On unbounded coordinates write the sequences using the three
        # nonnegative functions 1, 9^j-1 and 25^j-9^j. Scaling by 384.
        maps=[(384,0,0),(-66,68,-2),(9,-10,1)]
        active=[i for i,r in enumerate(n) if r>=L]
        def expand(b,m):
            if not b:
                return residual(m)
            i=active[len(b)-1]
            val=0
            for j,coeff in enumerate(maps[b[-1]]):
                if coeff:
                    v=list(m)
                    v[i]+=2*j
                    val+=coeff*expand(b[:-1],tuple(v))
            return val
        for b in product(range(3),repeat=len(active)):
            v=expand(b,n)
            if stationary or sharp:
                assert v==0,(n,b,v)
            else:
                assert v>=0 and (any(b) or v>0),(n,b,v)
            tests[len(b)]+=1
    print('coefficient tests',sorted(tests.items()),'total',sum(tests.values()))

if __name__=='__main__':
    check()
