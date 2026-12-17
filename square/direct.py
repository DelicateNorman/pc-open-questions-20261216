"""Exact direct cyclic contractions; int64 bounds in README.md."""
import json
from itertools import product
from pathlib import Path
import numpy as np

def states(n):
    return [x for x in product((0,1), repeat=n)
            if not any(a and b for a,b in zip(x, x[1:]+x[:1]))]

def matrix(rows,terms):
    n=len(rows[0])
    pos={x:i for i,x in enumerate(rows)}
    A=np.zeros((len(rows),len(rows)), dtype=np.int64)
    for j,y in enumerate(rows):
        for s in range(n):
            for w,c in terms.items():
                x=list(y)
                for k,a in enumerate(w):
                    t=(s+k)%n
                    if a=='I':continue
                    if y[t]!=int(a in 'DX'):break
                    x[t]=int(a in 'UX')
                else:
                    if tuple(x) in pos:A[pos[tuple(x)],j]+=c
    return A

def transfer(rows,z):
    a=np.array(rows,dtype=np.int64)
    return (a@a.T==0)*np.power(z,a.sum(axis=1))

def check(n,Q):
    rows=states(n)
    A=matrix(rows,Q)
    B=matrix(rows,{w[::-1]:v for w,v in Q.items()})
    T=transfer(rows,-1)
    assert np.array_equal(A@T,T@A)
    assert np.array_equal(B@T,T@B)
    V=transfer(rows,1)
    assert not np.array_equal(A@V,V@A)
    err=A-matrix(rows,{'X':1})
    assert not np.array_equal(err@T,T@err)
    assert (A-B).any()
    print(f"cycle {n}, {len(rows)} states: both commute; both negative controls detected")

if __name__=='__main__':
    Q=json.loads(Path(__file__).with_name("minus.json").read_text())["terms"]
    if not __debug__:
        raise RuntimeError("enable assertions")
    for n in range(5,15):
        check(n,Q)
