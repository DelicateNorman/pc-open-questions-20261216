"""Discrete reconnection identities in the computational basis."""
from itertools import permutations,product
from math import factorial
import numpy as np


def require(ok):
    if not ok:
        raise ArithmeticError("exchange control failed")


def edge(d,n):
    # Flatten one endpoint's n copies followed by the other endpoint's.
    strings=list(product(range(d),repeat=n))
    ids={x:j for j,x in enumerate(strings)}
    s=d**n
    avg=np.zeros((s*s,s*s),dtype=np.int64)
    forced=np.zeros_like(avg)
    for perm in permutations(range(n)):
        idx=[i*s+ids[tuple(x[k] for k in perm)] for i,x in enumerate(strings)]
        avg[np.ix_(idx,idx)]+=1
        if perm[0]==0:
            forced[np.ix_(idx,idx)]+=1
    # Use all n! matchings with no division. B is not unit-normalized.
    Bell=np.equal.outer(np.arange(d),np.arange(d)).reshape(-1).astype(np.int64)
    sh=(d,s//d,d,s//d)*2
    def pack(A):
        return A.reshape(sh).transpose(0,2,1,3,4,6,5,7).reshape(d*d,-1,d*d,(s//d)**2)
    deleted=np.einsum('i,iajb,j->ab',Bell,pack(avg),Bell)
    back=np.einsum('i,ab,j->iajb',Bell,deleted,Bell)
    require(np.array_equal(back,(n+d*d-1)*pack(forced)))
    require(not np.array_equal(back,n*pack(forced)))
    return avg,deleted


if __name__=="__main__":
    for d,end in ((2,5),(3,3),(4,2)):
        old=np.ones((1,1),dtype=np.int64)
        for n in range(1,end+1):
            avg,deleted=edge(d,n)
            require(np.array_equal(deleted,(n+d*d-1)*old))
            print("dimension, copies, pairings, unnormalized multiplier:",d,n,factorial(n),n+d*d-1)
            old=avg
