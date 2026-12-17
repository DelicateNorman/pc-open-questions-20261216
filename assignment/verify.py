"""Construct and certify a projected tree from integer sites and samples.

Integers may be scaled by a common positive denominator. Floating-point
optimization supplies only a candidate; the certificate is checked exactly.
"""
from itertools import permutations
import numpy as np
from scipy.optimize import linear_sum_assignment


def check(test):
    if not test:
        raise ValueError("certificate not verified")


def costs(x,y):
    X,Y=np.asarray(x),np.asarray(y)
    n=len(Y)
    check(1<=n<=10000 and X.shape==(n+1,2) and Y.shape==(n,2))
    for a in (X,Y):
        check(a.dtype.kind in "iu" and int(a.min())>=-1000000 and int(a.max())<=1000000)
        check(len(set(map(tuple,a)))==len(a))
    return -X.astype(np.int64) @ Y.astype(np.int64).T


def certify(w,h,tree):
    # Normalized offsets and one unordered edge per column, in column order.
    n=w.shape[1]
    check(len(h)==n+1 and len(tree)==n and h[0]==0)
    check(all(isinstance(z,(int,np.integer)) and abs(int(z))<=4*n*10**12 for z in h))
    adjusted=w+np.asarray(h,dtype=np.int64)[:,None]
    tie=adjusted==adjusted.min(axis=0)
    check(np.all(tie.sum(axis=0)==2))
    parent=list(range(n+1))
    def root(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    for j,e in enumerate(tree):
        a,b=sorted(e)
        check(all(isinstance(z,(int,np.integer)) for z in (a,b)))
        check(0<=a<b<=n and tie[a,j] and tie[b,j])
        x,y=root(a),root(b)
        check(x!=y)
        parent[x]=y
    check(len({root(i) for i in range(n+1)})==1)


def projected(X,Y):
    w=costs(X,Y)
    n=len(Y)
    i,J=linear_sum_assignment(w[1:])
    check(np.array_equal(i,np.arange(n)))
    a=w[:,J]
    diff=a-a[1:].diagonal()[None,:]
    d=np.r_[np.int64(0),diff[0]]
    for _ in range(n):
        z=np.minimum(d[1:],(d[:,None]+diff).min(axis=0))
        if np.array_equal(z,d[1:]):
            break
        d[1:]=z
    else:
        raise ValueError("no shortest-path certificate")
    slack=d[:,None]+diff-d[1:][None,:]
    check(slack.min()>=0)
    slack[np.arange(1,n+1),np.arange(n)]=1
    pred=slack.argmin(axis=0)
    tree=[None]*n
    for k,j in enumerate(J):
        tree[j]=tuple(sorted((int(pred[k]),k+1)))
    certify(w,d,tree)
    return d,tree


def exhaustive(X,Y):
    # Independent route: literal squared distances, every permutation.
    x=[tuple(map(int,p)) for p in X]
    y=[tuple(map(int,p)) for p in Y]
    n=len(y)
    cost=[[sum((a-b)**2 for a,b in zip(p,q)) for q in y] for p in x]
    rows=range(n+1)
    incident=[set() for _ in y]
    values=[]
    for r in rows:
        best=None
        count=0
        for perm in permutations(i for i in rows if i!=r):
            v=sum(cost[i][j] for j,i in enumerate(perm))
            if best is None or v<best:
                best,count,opt=v,1,perm
            elif v==best:
                count+=1
        check(count==1)
        for j,i in enumerate(opt):
            incident[j].add(i)
        # Remove omitted row constant; our cost convention is -x dot y.
        values.append(best+sum(a*a for a in x[r]))
    return [(a-values[0])//2 for a in values],[tuple(sorted(s)) for s in incident]


if __name__=="__main__":
    X=[(0,0),(10,0),(0,10)]
    for Y in [[(8,2),(2,7)],[(2,1),(6,9)],[(1,2),(9,6)]]:
        d,T=projected(X,Y)
        check((d.tolist(),T)==exhaustive(X,Y))
        print(Y,"heights",d.tolist(),"tree",T)
