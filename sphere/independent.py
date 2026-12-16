"""Cross-check jets by unisolvent interpolation, then regroup in SymPy and count roots."""
from fractions import Fraction as F
from math import comb,prod
from sympy import QQ, Rational, Poly, symbols
from sympy.polys.rings import ring
from verify import correction,coefficients,delay


def grid(k,budget):
    # Downward-closed weighted Newton grid; x_1,...,x_k have weights 1,...,k.
    if not k:
        yield ()
        return
    for a in range(budget//k+1):
        for rest in grid(k-1,budget-k*a):
            yield rest+(a,)


def jet(n,x,q):
    # Directly compute tan(b(w)), where b = w - ... + q w^(2n+1).
    b = [1]+[-a for a in x]+[q]
    g = [F(1)]
    for j in range(1,n+1):
        tail = sum((2*k+1)*b[k]*sum(g[i]*g[j-k-1-i] for i in range(j-k))
                   for k in range(j))
        g.append(b[j]+tail/(2*j+1))
    # [u^j] P_n(u) by the coefficient ratio, no tan kernel here.
    p = [F(1)]
    for j in range(2,n+1,2):
        p.append(-p[-1]*4*(n-j+2)*(n-j+1)/(j*(j-1)*(2*n-j+2)*(2*n-j+1)))
    def lagrange(d,k):
        # [u^d] psi^k = k/d [w^(d-k)] (1-X)^(-d) for X=sum x_i w^(2i).
        if not k:
            return int(d==0)
        if (d-k)%2 or d<k:
            return 0
        m = (d-k)//2
        row = [1]+[0]*m
        total = int(not m)
        for r in range(1,m+1):
            row = [sum(row[i-j]*x[j-1] for j in range(1,i+1)) for i in range(m+1)]
            total += comb(d+r-1,r)*row[m]
        return F(k,d)*total
    v = [sum(c*lagrange(n-2*i,k) for i,c in enumerate(p)) for k in range(n+1)]
    return sum(v[i]*v[j]*g[(i+j)//2] for i in range(n+1)
               for j in range(n+1) if (i+j)%2==0)


def regroup(n,poly):
    r,*args = ring(' '.join('y'+str(j) for j in range(n-1)),QQ)
    x = [None,args[0]]
    for j in range(2,n):
        x.append(x[-1]*sum(args[1:j]))
    f = sum(QQ(c.numerator,c.denominator)*prod(x[i] for i in key)
            for key,c in poly.items())
    expected = {}
    for k,v in coefficients(poly).items():
        counts = tuple(k.count(i) for i in range(1,n-1))
        for j,c in enumerate(v):
            if c:
                expected[(j+1,)+counts] = QQ(c.numerator,c.denominator)
    assert dict(f)==expected
    return coefficients(poly)


def sturm(n,c):
    t = symbols('t')
    g = {i: Poly.from_list([Rational(v.numerator,v.denominator) for v in p[::-1]],t,domain=QQ)
         for i,p in c.items()}
    # Only positive t is relevant; strip any initial zero at t=0.
    def positive(p):
        assert not p.is_zero
        if all(a>=0 for a in p.all_coeffs()):
            return
        while p.TC()==0:
            p = p.exquo(Poly(t,t,domain=QQ))
        assert p.TC()>0 and p.count_roots(0,Rational(1,15))==0
    special = set()
    if n>=8:
        special.add((1,1))
    if n==10:
        special.update([(1,)*4,(1,1,1,2)])
    for name,p in g.items():
        if name not in special:
            positive(p)
    for key in special:
        factor = 2 if n==10 and key in [(1,)*4,(1,1)] else 4
        positive(factor*g[key[1:]]*g[(1,)+key]-g[key]**2)


def run(n):
    poly = correction(n)
    C = F(1,(2*n+1)*prod(range(1,2*n,2))**2)
    assert C==delay(n)[2]
    count = 0
    for x in grid(n-1,n):
        val = sum(a*prod(x[i-1] for i in indices) for indices,a in poly.items())
        for q in (0,F(-7,11)):
            assert jet(n,x,q)==C+q-val
        count += 1
    groups = regroup(n,poly)
    sturm(n,groups)
    print('order',n,'Newton nodes',count,'regrouping and exact signs agree',flush=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for n in range(2,11):
        run(n)
