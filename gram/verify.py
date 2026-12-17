"""Exact covariance determinant checks for binary tilts at contrast five."""
from flint import fmpz_mpoly_ctx
import numpy as np
from itertools import permutations, combinations
from math import prod,comb


def cases(d):
    maps=[]
    for p in permutations(range(d)):
        ids=[sum(((x>>i)&1)<<p[i] for i in range(d)) for x in range(1<<d)]
        for flip in range(1<<d):
            maps.append([1<<(i^flip) for i in ids])
    done=set()
    for m in range(1<<(1<<d)):
        if m in done:continue
        ids=[i for i in range(1<<d) if (m>>i)&1]
        orbit={sum(f[i] for i in ids) for f in maps}
        done.update(orbit)
        yield m,len(orbit)


def determinant(m,d):
    ctx=fmpz_mpoly_ctx.get(tuple("xyzw"[:d]))
    t=ctx.gens()
    Z=sum((1+4*((m>>k)&1))*prod(t[i] for i in range(d) if (k>>i)&1)
          for k in range(1<<d))
    g=[Z.derivative(i) for i in range(d)]
    a=[[g[i]*(Z-t[i]*g[i]) if i==j else
        t[j]*(g[i]*g[j]-Z*g[i].derivative(j)) for j in range(d)] for i in range(d)]
    det=0
    for p in permutations(range(d)):
        inv=sum(y<z for i,y in enumerate(p) for z in p[:i])
        det+=(-1)**inv*prod(a[i][p[i]] for i in range(d))
    C=np.zeros((2*d-1,)*d,dtype=object)
    for idx,v in det.to_dict().items():
        C[tuple(map(int,idx))]=int(v)
    return C


def transform(c,M,dim):
    return np.moveaxis(np.moveaxis(c,dim,-1) @ M,-1,dim)


def boxes(C):
    d=C.ndim
    r=2*d-2
    M=np.array([[comb(r-i,j-i) if j>=i else 0 for j in range(r+1)]
                for i in range(r+1)],dtype=object)
    batch=C
    for i in range(d):
        batch=np.stack([transform(batch,A,batch.ndim-d+i) for A in [M,M[::-1]]])
    return batch.reshape((-1,)+(r+1,)*d)




def split(A):
    """Remove squares c*(x^(p/2)-x^(q/2))^2. Work on a copy."""
    d=A.ndim
    for I in np.argwhere(A<0):
        k=tuple(I)
        need=-int(A[k])
        av=[]
        for i in range(d):
            for j in range(i+1):
                delta=np.zeros(d,dtype=int)
                delta[i]=1
                if i!=j:delta[j]=-1
                p=I+delta
                q=I-delta
                if min(p.min(),q.min())<0 or max(p.max(),q.max())>2*d-2:continue
                x,y=tuple(p),tuple(q)
                cap=min(int(A[x]),int(A[y]))
                if cap>0:av.append((cap,x,y))
        for cap,x,y in sorted(av,reverse=True):
            take=min(cap,(need+1)//2)
            A[x]-=take
            A[y]-=take
            A[k]+=2*take
            need-=2*take
            if need<=0:break
        if need>0:return False
    return A.min()>=0
    return None


def det(A):
    total=0
    for p in permutations(range(len(A))):
        inv=sum(x>y for i,y in enumerate(p) for x in p[:i])
        total+=(-1)**inv*prod(A[i][p[i]] for i in range(len(A)))
    return total


def corner(C):
    # C uses the nonnegative odds variables in this chart, small box 0..1/255.
    if C.ndim!=4 or int(C[(0,)*4])<0:
        return False
    from fractions import Fraction
    Q=[[0]*4 for _ in range(4)]
    tail=Fraction(0)
    for I in np.ndindex(C.shape):
        e=sum(I)
        c=int(C[I])
        if e<2 and c<0:return False
        if e==2:
            i,j=[v for v,f in enumerate(I) for _ in range(f)]
            Q[i][j]=Q[j][i]=2*c if i==j else c
        if e>2 and c<0:
            tail+=Fraction(-c,255**(e-2))
    # Q = twice the quadratic form. Sylvester on Q - 4,000,000 I.
    for i in range(4):
        Q[i][i]-=4000000
    return tail<2000000 and all(det([row[:j] for row in Q[:j]])>0 for j in range(1,5))


def check_box(C,stats,exception):
    if C.min()>=0:
        stats['direct']+=1
        return True
    if split(C.copy()):
        stats['squares']+=1
        return True
    stats['subdivided']+=1
    # Invert first three variables to put the special vertex at zero.
    if exception:C=np.flip(C,axis=(0,1,2))
    r=2*C.ndim-2
    L=np.array([[comb(r-i,j-i)*2**(r-j) if j>=i else 0
                 for j in range(r+1)] for i in range(r+1)],dtype=object)
    queue=[(C,0,True)]
    while queue:
        B,n,origin=queue.pop()
        if B.min()>=0 or split(B.copy()):
            stats['verified children']+=1
            continue
        if n>=32:
            if not (origin and C.ndim==4 and corner(C)):
                return False
            stats['corner']+=1
            continue
        queue.append((transform(B,L,n%C.ndim),n+1,origin))
        queue.append((transform(B,L[::-1,::-1],n%C.ndim),n+1,False))
    return True


def census(d):
    from collections import Counter
    stats=Counter()
    for m,size in cases(d):
        stats['orbits']+=1
        stats['tables']+=size
        c=determinant(m,d)
        for i,A in enumerate(boxes(c)):
            if not check_box(A,stats,m==385):
                raise ArithmeticError((d,m,i))
    if stats['tables']!=2**(2**d):
        raise ArithmeticError("incomplete orbit cover")
    print("degree",d,dict(stats),flush=True)


if __name__=="__main__":
    for d in (2,3,4):
        census(d)
