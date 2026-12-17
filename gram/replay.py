"""Compare each determinant polynomial with a full interpolation grid."""
from itertools import product
from collections import Counter, deque
from math import prod
import numpy as np

from verify import cases, determinant, check_box


def require(cond, what):
    if not cond:
        raise ArithmeticError(what)


def orbits(d):
    # Generate the hypercube action using one flip and adjacent swaps.
    bits=list(product((0,1),repeat=d))
    def move(x,g):
        t=list(x)
        if g==0:
            t[0]^=1
        else:
            t[g-1],t[g]=t[g],t[g-1]
        return bits.index(tuple(t))
    generators=[[move(x,g) for x in bits] for g in range(d)]
    unseen=set(range(1<<len(bits)))
    result={}
    while unseen:
        start=next(iter(unseen))
        queue=deque([start])
        orbit={start}
        while queue:
            m=queue.popleft()
            for a in generators:
                r=sum(((m>>k)&1)<<i for i,k in enumerate(a))
                if r not in orbit:
                    orbit.add(r)
                    queue.append(r)
        unseen.difference_update(orbit)
        result[min(orbit)]=len(orbit)
    return result


def det_by_rows(A):
    if len(A)==1:return A[0][0]
    return sum((-1)**i*col*det_by_rows([row[:i]+row[i+1:] for row in A[1:]])
               for i,col in enumerate(A[0]))


def replay(d):
    models=dict(cases(d))
    require(models==orbits(d),"orbit census")
    r=2*d-2
    axis=range(1,r+2)
    grid=np.array(list(product(axis,repeat=d)),dtype=np.int64)
    bits=np.array([[(k>>i)&1 for i in range(d)] for k in range(2**d)],dtype=np.int64)
    # At most 16 summands, each at most 5*7**4. The raw second-order
    # products below fit in int64; determinants use Python integers.
    wt=np.prod(1+(grid[:,None,:]-1)*bits[None,:,:],axis=-1)
    P=np.array([[t**i for i in range(r+1)] for t in axis],dtype=object)
    for m in models:
        weights=wt*[1+4*((m>>k)&1) for k in range(2**d)]
        Z=weights.sum(axis=1)
        mu=weights @ bits
        H=[]
        for i in range(d):
            row=[]
            for j in range(d):
                cov=(weights @ (bits[:,i]*bits[:,j]))*Z-mu[:,i]*mu[:,j]
                row.append((cov if i==j else -cov).astype(object))
            H.append(row)
        direct=det_by_rows(H)
        block=determinant(m,d)
        for _ in range(d):
            block=np.tensordot(block,P,axes=(0,1))
        pred=block.flatten()*grid.prod(axis=1).astype(object)
        require(np.array_equal(pred,direct),("polynomial mismatch",d,m))
    print("degree, representatives, exact grid evaluations:",d,len(models),
          len(models)*len(grid),flush=True)

if __name__=="__main__":
    for degree in (2,3,4):
        replay(degree)
    for row,answer in [([1,-2,1],True),([1,-3,1],False),
                       ([1,-5,4],False),([-1,2,3],False)]:
        test=np.zeros((3,3),dtype=object)
        test[:,0]=row
        require(check_box(test,Counter(),False)==answer,("sign test",row))
    from verify import corner
    test=np.zeros((7,)*4,dtype=object)
    for i in range(4):
        test[tuple(2*(j==i) for j in range(4))]=3000000
    require(corner(test),"positive corner")
    test[1,1,0,0]=7000000
    require(not corner(test),"indefinite quadratic")
    test[1,1,0,0]=0
    test[0,0,3,0]=-10**10
    require(not corner(test),"negative tail")
    print("4 sign controls and 3 corner controls passed")
