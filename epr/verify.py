"""Exact finite checks of the bipartite six-vertex construction."""
from fractions import Fraction as Q
from itertools import product
from sympy import eye, Matrix, Rational, kronecker_product, trace


def demand(test):
    if not test:
        raise ValueError("unverified")


def word_edges(n,edges,m):
    demand(type(m) is int and m>0 and len(edges)>0)
    for i,j,h,b in edges:
        demand(0<=i<j<n and abs(b)<=1 and 0<h<=Q(1,4))
    return (edges+edges[::-1])*m


def native(n,edges,m):
    # Original Bell projectors, using tensor products of one-site matrix units.
    out=eye(2**n)
    for i,j,h,b in word_edges(n,edges,m):
        a=eye(2**n)
        for coeff,words,sign in [(b+1,[(0,1),(1,0)],1),(b-1,[(0,0),(1,1)],-1)]:
            for u,v in product(range(2),repeat=2):
                terms=[eye(2)]*n
                for l,k in enumerate((i,j)):
                    e=Matrix.zeros(2)
                    e[words[u][l],words[v][l]]=1
                    terms[k]=e
                a-=Rational(h*coeff/2)*sign**(u+v)*kronecker_product(*terms)
        out=out*a
    return Q(trace(out))


def color(n,edges):
    for spins in product([0,1],repeat=n):
        if all(spins[i]!=spins[j] for i,j,_,_ in edges):
            return spins
    raise ValueError("nonbipartite")


def oriented(n,edges,m):
    color(n,edges)
    word=word_edges(n,edges,m)
    lines=[[] for _ in range(n)]
    for index,(i,j,_,_) in enumerate(word):
        lines[i].append(2*index)
        lines[j].append(2*index+1)
    prev={x:w[k-1] for w in lines for k,x in enumerate(w)}
    demand(all(x//2!=y//2 for x,y in prev.items()))
    total=Q(0)
    # A bit is one on a directed wire pointing along increasing time.
    for bits in product((0,1),repeat=2*len(word)):
        weight=Q(1)
        for k,(_,_,h,b) in enumerate(word):
            x,y=2*k,2*k+1
            incoming=(bits[prev[x]],bits[prev[y]],1-bits[x],1-bits[y])
            if sum(incoming)!=2:
                weight=0
                break
            pair=tuple(i+1 for i,v in enumerate(incoming) if v)
            if pair in [(1,2),(3,4)]:
                continue
            if pair in [(1,3),(2,4)]:
                weight*=h
            else:
                weight*=1-h*b
        total+=weight
    return total*(1<<sum(len(w)==0 for w in lines))


if __name__=="__main__":
    examples=[(2,[(0,1)],2),(4,[(0,1),(1,2)],1),
              (4,[(0,1),(0,2),(0,3)],1),(4,[(0,1),(1,2),(2,3),(0,3)],1)]
    for n,pairs,m in examples:
        for b in [Q(-1),Q(-3,7),Q(0),Q(2,3),Q(1)]:
            edges=[(i,j,Q(1,k+4),b) for k,(i,j) in enumerate(pairs)]
            z=oriented(n,edges,m)
            demand(z==native(n,edges,m))
            print(pairs,m,b,z)
    edges=[(i,j,Q(1,9),Q(k-1,2)) for k,(i,j) in enumerate(examples[-1][1])]
    demand(oriented(4,edges,1)==native(4,edges,1))
    print("21 exact traces agree, including heterogeneous bonds")
