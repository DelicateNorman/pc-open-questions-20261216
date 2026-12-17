"""A sharpness example for the short-row rank argument, over the rationals."""
from fractions import Fraction as Q
from itertools import combinations


def rank(rows):
    pivots={}
    for row in rows:
        row=list(map(Q,row))
        while any(row):
            i=next(j for j,c in enumerate(row) if c)
            if i not in pivots:
                pivots[i]=[c/row[i] for c in row]
                break
            row=[x-row[i]*z for x,z in zip(row,pivots[i])]
    return len(pivots)


def cube(n):
    # g_i = X_i with inverse phases on the two orientations of an edge;
    # the Z generators are fixed. A potential on vertices gives gradients.
    edges=[(x,i) for x in range(2**n) for i in range(n) if not x&(1<<i)]
    grad=[]
    for x,i in edges:
        grad.append([int(y==x+(1<<i))-int(y==x) for y in range(2**n)])
    curl=[]
    for i,j in combinations(range(n),2):
        for x in range(2**n):
            if x&((1<<i)|(1<<j)):
                continue
            row=[0]*len(edges)
            for edge,value in [((x,i),1),((x+(1<<i),j),1),((x+(1<<j),i),-1),((x,j),-1)]:
                row[edges.index(edge)]=value
            curl.append(row)
    assert not any(sum(a*b for a,b in zip(face,g)) for face in curl for g in zip(*grad))
    assert rank(grad)==len(edges)-rank(curl)==2**n-1
    print(n,"qubits, edges",len(edges),"square constraints",len(curl),
          "rank",rank(curl),"free directions",rank(grad))


for i in range(1,5):
    cube(i)
