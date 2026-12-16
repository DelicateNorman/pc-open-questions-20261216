"""Exact, sufficient test for a strict violation of Dong et al., Conjecture 1."""
import json
from collections import defaultdict
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
import sys
from sympy import Matrix, I, Poly, Rational, Symbol, QQ

Y2 = Matrix([[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]])
X = Symbol("x")

def need(test,msg):
    if not test:
        raise ValueError(msg)

def parse(data):
    need(type(data) is dict and set(data)=={'m','n','terms','bits','depth'},'fields')
    m,n,prec,depth = [data[k] for k in ('m','n','bits','depth')]
    need(all(type(v) is int for v in (m,n,prec,depth)) and 2<=m<=n
         and prec>0 and depth>=0,'parameters')
    v = {}
    need(type(data['terms']) is list and data['terms'],'empty input')
    for t in data['terms']:
        need(type(t) is list and len(t)==3,'term format')
        b,r,s = t
        need(type(b) is str and set(b)<={'0','1'} and len(b)==m+n and b not in v,
             'unique bit strings required')
        need(type(r) is int and type(s) is int and (r or s),'Gaussian integers required')
        v[b]=r+I*s
    return m,n,v,prec,depth

def marginal(v,kept):
    # Use only occupied row and column labels except for two-qubit outputs.
    columns = defaultdict(dict)
    rows = {}
    for b,z in v.items():
        a = ''.join(b[i] for i in kept)
        c = ''.join(s for i,s in enumerate(b) if i not in kept)
        r = int(a,2) if len(kept)==2 else rows.setdefault(a,len(rows))
        columns[c][r]=z
    dim = 4 if len(kept)==2 else len(rows)
    cols = list(columns.values())
    A = Matrix(dim,len(cols),lambda i,j:cols[j].get(i,0))
    rho = A*A.H
    return (rho/rho.trace()).applyfunc(lambda x:x.expand())

def rootsqrt(x,scale):
    # Dyadic lower and upper bounds on sqrt(x), x rational and nonnegative.
    r = F(x)
    need(r>=0,'negative root endpoint')
    p = r.numerator*scale**2
    j = isqrt(p//r.denominator)
    return F(j,scale),F(j+(j*j*r.denominator!=p),scale)

def concurrence(rho,bits):
    R = (rho*Y2*rho.conjugate()*Y2).applyfunc(lambda x:x.expand())
    polynomial = Poly(R.charpoly(X).as_expr(),X,domain=QQ)
    d = 1<<bits
    vals = []
    for (l,h),mult in polynomial.intervals(eps=Rational(1,d*d)):
        need(h>=0,'negative eigenvalue')
        vals.extend([(rootsqrt(max(0,l),d)[0],rootsqrt(h,d)[1])]*mult)
    need(len(vals)==4,'not four real roots')
    # intervals are ordered, counting multiplicities
    low = max(F(0),vals[3][0]-sum(y for x,y in vals[:3]))
    high = max(F(0),vals[3][1]-sum(x for x,y in vals[:3]))
    return low,high

def measures(m,n,v,bits):
    A = marginal(v,tuple(range(m)))
    purity = F((A*A).trace().expand())
    need(F(1,2**m)<=purity<=1,'purity out of range')
    values = [concurrence(marginal(v,(i,m+j)),bits) for i in range(m) for j in range(n)]
    return purity,values

def separates(m,P,bound,depth):
    """Can we certify U_m(P)<bound? On each face rescale the largest a_k to 1."""
    need(type(m) is int and m>=2 and type(depth) is int and depth>=0
         and isinstance(P,F) and isinstance(bound,F) and F(1,2**m)<=P<=1,'bad bound data')
    weights = [comb(m,i) for i in range(m+1)]
    links = [comb(m-1,i) for i in range(m)]
    def N(a):return sum(w*x*x for w,x in zip(weights,a))
    def R(a):return sum(w*x**4 for w,x in zip(weights,a))
    def S(a):return sum(w*x*y for w,x,y in zip(links,a,a[1:]))
    top = 1<<depth
    count = 0
    for i in range(m+1):
        start = [0]*(m+1)
        start[i] = top
        todo = [(start,[top]*(m+1))]
        while todo:
            a,b = todo.pop()
            count += 1
            low,high = N(a)**2,N(b)**2
            if R(a)*P.denominator>P.numerator*high or R(b)*P.denominator<P.numerator*low:
                continue
            if 4*m*S(b)**2*bound.denominator<bound.numerator*low:
                continue
            width,j = max((y-x,k) for k,(x,y) in enumerate(zip(a,b)))
            if width<=1:
                return False,count
            mid = (a[j]+b[j])//2
            l,h = b.copy(),a.copy()
            l[j]=h[j]=mid
            todo.extend([(a,l),(h,b)])
    return True,count

def check(data):
    m,n,v,bits,depth=parse(data)
    P,values=measures(m,n,v,bits)
    y = sum((x*x for x,_ in values),F(0))
    ok,count=separates(m,P,y,depth)
    return ok,P,y,count

if __name__=='__main__':
    src = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('five.json')
    ok,P,y,count = check(json.loads(src.read_text()))
    print('purity',P,'certified score lower bound',y,'boxes visited',count)
    print('Strict violation: independently replay.' if ok else 'INCONCLUSIVE: no violation certified.')
