"""Numerical exploration only. Recheck the best rounded pair by integer arithmetic."""
import itertools as it
from math import comb
import numpy as np
from verify import evaluate

def tensor(a,b,c):
    V=tuple(range(2*(a+b+c)))
    basis=[list(it.combinations(V,2*i)) for i in (a,b,c)]
    look=[{t:j for j,t in enumerate(L)} for L in basis]
    rows=[]
    for i,I in enumerate(basis[0]):
        rem=[v for v in V if v not in I]
        si=sum(I)-len(I)*(len(I)-1)//2
        for js in it.combinations(range(len(rem)),2*b):
            J=tuple(rem[j] for j in js)
            K=tuple(v for v in rem if v not in J)
            sj=sum(js)-b*(2*b-1)
            rows.append((i,look[1][J],look[2][K],(-1)**(si+sj)))
    return basis,np.array(rows,dtype=int).T.copy()

def run(a,b,c,runs):
    rng=np.random.default_rng(123456)
    basis,(i,j,k,s)=tensor(a,b,c)
    index=(i,j,k)
    exact=comb(a+b,a)*comb(a+c,a)/comb(a+b+c,a)
    def unit(v):
        return v/np.linalg.norm(v)
    def axis(h):
        p,q=(h+1)%3,(h+2)%3
        z=s*vec[p][index[p]]*vec[q][index[q]]
        return np.bincount(index[h],weights=z.real)-1j*np.bincount(index[h],weights=z.imag)
    def integer(x,t):
        rows=[]
        for I,z in zip(basis[t],x):
            r,u=round(float(10**12*z.real)),round(float(10**12*z.imag))
            if r or u:
                rows.append([list(I),r,u])
        return rows
    vals=[]
    best=None
    for run in range(runs):
        vec=[unit(rng.normal(size=len(L))+1j*(run%2)*rng.normal(size=len(L))) for L in basis]
        for step in range(45):
            for h in range(3):
                vec[h]=unit(axis(h))
        val=abs(np.vdot(axis(2),vec[2]))**2
        vals.append(float(val))
        if best is None or val>best[0]:
            best=val,vec[:2]
    ans,target=evaluate([a+b+c,integer(best[1][0],0),integer(best[1][1],1)])
    assert abs(float(ans)-best[0])<1e-9 and float(target)==exact
    print((a,b,c),runs,'runs; min, max:',min(vals),max(vals),'target',target,
          'rounded strictly larger?',ans>target,flush=True)
    if ans>target:
        raise ArithmeticError('Inspect rounded candidate before proceeding.')

if __name__=='__main__':
    run(1,2,2,8)
    run(2,2,2,16)
    run(2,2,3,4)
