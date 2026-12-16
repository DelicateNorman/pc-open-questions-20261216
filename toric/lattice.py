"""Exact polytope calculations in dimension four; no numerical hull routine."""
import gzip
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from flint import fmpz_mat

ORIGIN=(0,0,0,0)
HERE=Path(__file__).resolve().parent

def demand(test,msg):
    if not test:
        raise ValueError(msg)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def facets(vertices):
    # The source is a list of reflexive polytopes containing zero in
    # the interior. Normalize every facet as <a,x> <= 1.
    out=set()
    for rows in combinations(vertices,4):
        B=fmpz_mat(rows)
        if not B.det():
            continue
        rhs=B.solve(fmpz_mat([[1]]*4))
        vals=[rhs[i,0] for i in range(4)]
        den=abs(int(B.det()))
        normal=tuple(int(den*x) for x in vals)
        if any(dot(v,normal)>den for v in vertices):
            continue
        demand(all(x.denominator==1 for x in vals),'not reflexive')
        out.add(tuple(map(int,vals)))
    demand(len(out)>=5,'missing facets')
    return sorted(out)

def inside(vertices,normals,k):
    # Slice the bounding box perpendicular to the longest coordinate.
    # Every remaining integer interval is evaluated exactly.
    limits=[(k*min(col),k*max(col)) for col in zip(*vertices)]
    axes=sorted(range(4),key=lambda i:limits[i][1]-limits[i][0])
    i,j,l,h=axes
    forms=[(v[i],v[j],v[l],v[h]) for v in normals]
    answer=[]
    for a,b,c in product(*(range(limits[t][0],limits[t][1]+1) for t in (i,j,l))):
        lo,hi=limits[h]
        for s,t,u,w in forms:
            right=k-s*a-t*b-u*c
            if w>0:
                hi=min(hi,right//w)
            elif w<0:
                lo=max(lo,-(right//(-w)))
            elif right<0:
                lo,hi=1,0
            if hi<lo:
                break
        for point in range(lo,hi+1):
            z=[0]*4
            z[i],z[j],z[l],z[h]=a,b,c,point
            answer.append(tuple(z))
    return sorted(answer)

def lattice(X,k):
    normals=facets(X)
    points=inside(X,normals,1)
    support=[v for v in points if sum(dot(a,v)==1 for a in normals)>=2]
    demand(len(support)==10 and all(tuple(v) in support for v in X),'support mismatch')
    return support,inside(X,normals,k)

def read_cases():
    data=gzip.decompress((HERE/'classes.jsonl.gz').read_bytes())
    demand(hashlib.sha256(data).hexdigest()=='fb1f5ff98e2a03516cdf8ce544ba2798e6496a963e5dd36d3d8745d7e819f417','unrecognized input')
    rows={a:(i,v) for a,i,v in map(json.loads,data.splitlines())}
    demand(len(rows)==16608,'wrong class count')
    return rows

def pivots(A):
    R,rank=A.rref()
    return [next(j for j in range(R.ncols()) if R[i,j]) for i in range(rank)]
