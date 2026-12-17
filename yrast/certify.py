"""Finite density certificate checker. No verdict on a limiting law. Uses python-flint."""
import json
import sys
from math import prod
from flint import arb, acb, arb_mat, fmpq, ctx

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def integer(x):
    require(type(x) is int and abs(x)<10**90, "integer required, at most 90 digits")
    return x

def rational(pair):
    require(type(pair) is list and len(pair)==2, "fraction pair required")
    a,b=map(integer,pair)
    require(0<b<=10**6 and abs(a)<=10**6, "fraction range")
    return arb(fmpq(a,b))

def enclose(row,p,n,L):
    require(type(row) is list and len(row)==n,"root count")
    z=[arb(fmpq(integer(v),10**64)) for v in row]
    rad=arb(fmpq(1,10**50))
    c=L/n
    for j,a in enumerate(z):
        e=L*a+sum(2*((a-b)/c).atan() for b in z)-arb.pi()*(2*j+1-n+2*(j>=n-p))
        require(abs(e)<L*rad,"root residual")
    x=[a+arb(0,rad) for a in z]
    require(all(a<b for a,b in zip(x,x[1:])),"unresolved order")
    return x

def density(case):
    ctx.prec=384
    require(type(case) is dict and set(case)=={'N','Lambda','y','tau','roots','lo','hi'},"schema")
    n=integer(case['N'])
    L,z,t=map(rational,[case['Lambda'],case['y'],case['tau']])
    require(2<=n<=12 and L>0 and t>=0,"parameter range")
    require(type(case['roots']) is list and len(case['roots'])==n,"sector count")
    X=[enclose(row,p,n,L) for p,row in enumerate(case['roots'])]
    E=[sum(a*a for a in x) for x in X]
    c=L/n
    q=2*arb.pi()/L
    def K(v):
        return 2*c/(c*c+v*v)
    def norm(x):
        rows=[[(L+sum(K(a-h) for h in x) if i==j else 0)-K(a-b)
               for j,b in enumerate(x)] for i,a in enumerate(x)]
        d=arb_mat(rows).det()
        require(d>0,"Gaudin minor")
        return d.sqrt()
    G=list(map(norm,X))
    def factor(p,r):
        x,y=X[p],X[r]
        cross=prod(b-a for b in y for a in x)
        require(abs(cross)>0,"unresolved cross differences")
        pref=(-1)**(n*(n+1)//2)*q*(p-r)/cross
        U=[]
        for i,a in enumerate(x):
            for j in range(i):
                dx,dy=a-x[j],y[i]-y[j]
                pref*=dx*dy*(K(dy)/K(dx)).sqrt()
            if i==n-1:
                continue
            d=prod(b-a for b in y)/prod(b-a for j,b in enumerate(x) if i!=j)
            row=[d*(K(a-v)-K(x[-1]-v)) for v in x[:-1]]
            row[i]+=2*prod(acb(b-a,c)/acb(v-a,c) for b,v in zip(y,x)).imag
            U.append(row)
        F=L*pref*arb_mat(U).det()/(n*G[p]*G[r])
        require(F.is_finite() and (r>p+1 or F>0),"form factor")
        return F
    return 1+sum(2*(-1)**(r-p)*factor(p,r)*((E[r]-E[p])*t-q*(r-p)*z).cos()/n
                 for r in range(n) for p in range(r))

def check(case):
    v=density(case)
    lo,hi=map(integer,[case['lo'],case['hi']])
    require(0<hi-lo<=4 and v.is_finite() and lo<v*10**12 and v*10**12<hi,"claimed bounds")
    return v

def unique(entries):
    d=dict(entries)
    require(len(entries)==len(d),"duplicate field")
    return d

if __name__=='__main__':
    try:
        if len(sys.argv)!=2:
            raise ValueError("use python certify.py certificate.json")
        with open(sys.argv[1],encoding='utf-8') as f:
            case=json.load(f,object_pairs_hook=unique)
        v=check(case)
    except (ValueError,ArithmeticError,TypeError,OSError,RecursionError) as exc:
        sys.exit("NOT CERTIFIED: "+str(exc))
    print("CERTIFIED finite density only:",case['N'],case['Lambda'],case['y'],case['tau'],v.str(22))
