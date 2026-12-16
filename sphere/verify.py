"""Rational jet and Bernstein certificates for orders 2 through 10. Python 3.12."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import factorial, comb, prod

# Sparse monomials in x_j: (1,1,3) means x_1^2 x_3.
ONE = {(): F(1)}

def accumulate(out, p, factor=1, extra=()):
    for i,c in p.items():
        key = tuple(sorted(i+extra))
        out[key] = out.get(key,0) + c*factor
        if not out[key]:
            del out[key]

def multiply(p,q):
    out = {}
    for i,c in p.items():
        accumulate(out,q,c,i)
    return out

def delay(n):
    # M[r] is the coefficient of u^(r+1) in tan u, via (tan)' = 1+tan^2.
    M = [F(1)]
    for r in range(1,2*n+1):
        M.append(sum((M[i]*M[r-2-i] for i in range(r-1)),F(0))/(r+1))
    p = [(-1)**(j//2)*comb(n,j)*F(2**j*factorial(2*n-j),factorial(2*n))
         if j%2==0 else F(0) for j in range(n+1)]
    expected = F(1,(2*n+1)*prod(range(1,2*n,2))**2)
    # Coefficient of u^n in P_n times each column of the tangent kernel.
    for j in range(n+1):
        assert sum(p[k]*M[n-k+j] for k in range(n+1))==(expected if j==n else 0)
    return M,p,expected

def powers(n):
    # V[a][d] = [u^d] psi(u)^a. Compute higher powers before psi_d.
    V = [[{} for _ in range(n+1)] for _ in range(n+1)]
    V[0][0]=V[1][1]=ONE
    for d in range(2,n+1):
        for a in range(2,d+1):
            for j in range(1,d):
                accumulate(V[a][d],multiply(V[1][j],V[a-1][d-j]))
        for i in range(1,(d-1)//2+1):
            accumulate(V[1][d],V[2*i+1][d],extra=(i,))
    return V

def correction(n):
    M,p,_ = delay(n)
    V = powers(n)
    # T[a][j] = [u^n] P_n(u) psi(u)^a u^j.
    T = [[{} for _ in range(n+1)] for _ in range(n+1)]
    for a in range(n+1):
        for j in range(n+1-a):
            for d in range(a,n-j+1):
                accumulate(T[a][j],V[a][d],p[n-j-d])
    out = {}
    for k in range(1,n):
        for a in range(max(0,2*k-n),min(n,2*k)+1):
            b = 2*k-a
            for i in range(n-a+1):
                for j in range(n-b+1):
                    if M[i+j]:
                        accumulate(out,multiply(T[a][i],T[b][j]),M[i+j],(k,))
    assert all(0<sum(k)<=n for k in out)
    return out

def coefficients(poly):
    # x_j = t * product_{i<j}(v_1+...+v_i); remove one common factor t.
    groups = defaultdict(Counter)
    for indices,c in poly.items():
        multi = {():1}
        for j in indices:
            for i in range(1,j):
                multi = multiply(multi,{(k,):1 for k in range(1,i+1)})
        for mon,a in multi.items():
            groups[mon][len(indices)-1] += a*c
    return {m:[v[k] for k in range(max(v)+1)] for m,v in groups.items() if any(v.values())}

def convolution(a,b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out

def positive(c):
    """Nonnegative on [0,1/15] and strictly positive on (0,1/15]."""
    if min(c)>=0:
        assert max(c)>0
        return 1
    while not c[0]:
        c = c[1:]
    n = len(c)-1
    # Power basis in t to Bernstein basis in u=15t.
    b = [sum(F(c[i])*comb(j,i)/(15**i*comb(n,i)) for i in range(j+1))
         for j in range(n+1)]
    def certify(b,depth):
        if min(b)>0:
            return 1
        assert depth<32 and b[0]>0 and b[-1]>0, b
        left,right = [b[0]],[b[-1]]
        while len(b)>1:
            b = [(x+y)/2 for x,y in zip(b,b[1:])]
            left.append(b[0])
            right.append(b[-1])
        return certify(left,depth+1)+certify(right[::-1],depth+1)
    return certify(b,0)

def verify(n):
    poly = correction(n)
    c = coefficients(poly)
    if n==2:
        assert poly=={(1,):F(1,3)}
    # Group problematic coefficients with the adjacent powers of v_1.
    centers = [] if n<=7 else [(1,1)]
    if n==10:
        centers.extend([(1,)*4,(1,1,1,2)])
    triples = [(m[1:],m,(1,)+m) for m in centers]
    used = Counter(j for lo,_,hi in triples for j in (lo,hi))
    assert not set(centers).intersection(used)
    leaves = sum(positive(v) for k,v in c.items() if k not in centers)
    for lo,m,hi in triples:
        lhs,rhs = convolution(c[lo],c[hi]),convolution(c[m],c[m])
        f = [F(0)]*max(len(lhs),len(rhs))
        for j,x in enumerate(lhs):
            f[j] += 4*x/(used[lo]*used[hi])
        for j,x in enumerate(rhs):
            f[j] -= x
        leaves += positive(f)
    print('order',n,'monomials',len(poly),'groups',len(c),
          'triples',len(triples),'certified intervals',leaves,flush=True)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for n in range(2,11):
        verify(n)
