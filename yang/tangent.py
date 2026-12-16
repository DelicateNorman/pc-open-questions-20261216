"""Exact test for 12 orbitals, N=8, K=4; integral square matrices."""
import itertools as it
import numpy as np
from fractions import Fraction

D=12
def subsets(k):
    return list(it.combinations(range(D),k))
def pairs(k):
    return {tuple(j for i in I for j in (2*i,2*i+1)) for I in it.combinations(range(6),k)}
basis=subsets(4)
offset={v:i for i,v in enumerate(basis)}
u=np.array([int(i in pairs(2)) for i in basis],dtype=np.int64)
I=np.eye(len(u),dtype=np.int64)
A=np.zeros_like(I)
B=np.zeros_like(I)
for s in pairs(4):
    for r in it.combinations(s,4):
        c=tuple(i for i in s if i not in r)
        sign=(-1)**sum(i>j for i in r for j in c)
        A[offset[r],offset[c]]=sign
# In a separate action, wedge the 4-form with an arbitrary input,
# use inversions of the full permutation, and pair with the top form.
for i,r in enumerate(basis):
    for v in pairs(2):
        if not set(r).isdisjoint(v):
            continue
        c=tuple(j for j in range(D) if j not in r+v)
        t=r+v+c
        inv=sum(sum(y<x for y in t[k+1:]) for k,x in enumerate(t))
        B[i,offset[c]]=(-1)**inv
assert (A==A.T).all() and (A==B).all()
assert u @ u==15 and (B @ u==6*u).all()
assert np.abs(B).sum(axis=1).max()<=6
Z=B @ B
assert Z.trace()==15*70
assert ((Z-I) @ (Z-9*I)==63*np.outer(u,u)).all()
print('4-form dimension, paired support, unnormalized cube:',len(u),u @ u,u @ B @ u)
print('squared top value:',Fraction(36,15),'four-body RDM trace:',Z.trace()//15)
print('residual eigenvalues 1 or 9 on orthogonal complement (before dividing by 15)')
assert Z.trace()-36-(len(u)-1)==8*65
print('multiplicity at 9:',(Z.trace()-36-(len(u)-1))//8)

# Differentiate the natural action of SU(12) directly on 4-subsets.
def unit(i,j):
    col=np.zeros_like(u)
    for r in pairs(2):
        if j not in r or (i in r and i!=j):
            continue
        v=list(r)
        t=v.index(j)
        v[t]=i
        s=sorted(v)
        col[offset[tuple(s)]]+=(-1)**(t+s.index(i))
    return col

re=[unit(i,j)-unit(j,i) for i,j in it.combinations(range(D),2)]
im=[unit(i,j)+unit(j,i) for i,j in it.combinations(range(D),2)]
im.extend(unit(i,i)-unit(0,0) for i in range(1,D))
def rank_mod(cols):
    piv={}
    for v in cols:
        v=v%101
        while v.any():
            p=np.flatnonzero(v)[0]
            if p not in piv:
                piv[p]=v*pow(int(v[p]),-1,101)%101
                break
            v=(v-v[p]*piv[p])%101
    return len(piv)

for cols,sign in [(re,1),(im,-1)]:
    T=np.stack(cols,axis=1)
    assert not (u @ T).any()
    assert (B @ T==3*sign*T).all()
r,s=rank_mod(re),rank_mod(im)
assert r+s==65
print('SU(12) tangent ranks mod 101:',r,s)
