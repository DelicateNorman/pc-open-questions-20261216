"""Exact finite-dimensional fixed-phase checks. Python 3 and python-flint."""
from flint import nmod_mat
from random import Random

def rank(D,p):
    rng=Random(p)
    basis=[(i,d-i) for d in range(1,D+1,2) for i in range(d+1)]
    def power(x):
        res=[1]
        for _ in range(D):res.append(res[-1]*x%p)
        return res
    rows=[]
    while len(rows)<len(basis)+8:
        s,t=rng.randrange(1,p),rng.randrange(1,p)
        if (1+s*s)*(1+t*t)*(s*s-t*t)%p==0:continue
        x=-s*pow(1+s*s,-1,p)%p
        y=-t*pow(1+t*t,-1,p)%p
        a,b,c,d=map(power,(s-t,x-y,s+t,x+y))
        v=[((s+t)*a[i]*b[j]-(s-t)*c[i]*d[j])%p for i,j in basis]
        assert v[basis.index((1,0))]==0
        assert (2*v[basis.index((0,1))]+v[basis.index((1,2))])%p==0
        rows.append(v)
    A=nmod_mat(rows,p)
    print('D',D,'prime',p,'matrix',len(rows),len(basis),'rank',A.rank())
    assert A.rank()==len(basis)-2
if __name__=='__main__':
    rank(15,65537)
    rank(31,1000003)
    rank(51,1000033)
