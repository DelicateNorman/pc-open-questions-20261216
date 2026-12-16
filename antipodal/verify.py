"""Exact, potentially expensive, test for an 8x8 rational QMIEP obstruction."""
from itertools import combinations, permutations
from pathlib import Path
import json,sys

N = 8
ZERO, ONE = (0,0), (1,0)
CONST = (0,)*(N-1)

def require(cond, why):
    if not cond:
        raise ValueError(why)

def add(a,b):
    return (a[0]+b[0], a[1]+b[1])

def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def bar(a):
    return (a[0],-a[1])

def norm(a):
    return abs(a[0])+abs(a[1])

def read(doc):
    require(type(doc) is dict and set(doc)=={'den','rows','power'}, 'bad fields')
    q,U,k = doc['den'],doc['rows'],doc['power']
    require(type(q) is int and q>0 and type(k) is int and k>=1, 'positive integers needed')
    require(type(U) is list and len(U)==N, 'need eight rows')
    for row in U:
        require(type(row) is list and len(row)==N, 'need eight entries per row')
        for z in row:
            require(type(z) is list and len(z)==2 and all(type(x) is int for x in z),
                    'expected Gaussian integer')
    V = [[tuple(z) for z in row] for row in U]
    for i in range(N):
        for j in range(i+1):
            a = ZERO
            for x,y in zip(V[i],V[j]):
                a = add(a,mul(x,bar(y)))
            require(a==((q*q if i==j else 0),0), 'not unitary')
    return V,q,k

def minor(V,S):
    a = ZERO
    for perm in permutations(S):
        inv = sum(i>j for i,j in combinations(perm,2))
        term = ((-1)**inv,0)
        for i,j in zip(S,perm):
            term = mul(term,V[i][j])
        a = add(a,term)
    return a

def coeff(V,q,r):
    # q^3 e_r(D V/q) for r=1 or 3; z_0 fixed to one
    f = {}
    for S in combinations(range(N),r):
        a = mul((q**(3-r),0),minor(V,S))
        if a!=ZERO:
            f[tuple(int(i in S) for i in range(1,N))] = a
    return f

def times(f,g):
    h = {}
    for i,x in f.items():
        for j,y in g.items():
            e = tuple(a+b for a,b in zip(i,j))
            h[e] = add(h.get(e,ZERO),mul(x,y))
    return {i:x for i,x in h.items() if x!=ZERO}

def residual(V,q):
    R = {}
    for r in (1,3):
        f = coeff(V,q,r)
        g = {tuple(-a for a in i):bar(x) for i,x in f.items()}
        for i,x in times(f,g).items():
            R[i] = add(R.get(i,ZERO),x)
    return {i:x for i,x in R.items() if x!=ZERO}

def excludes(R,limit):
    C = sum(map(norm,R.values()))
    if C==0:
        return False
    # F = C - R. Keep all coefficients and scales integral.
    f = {i:(-x,-y) for i,(x,y) in R.items()}
    f[CONST] = add(f.get(CONST,ZERO),(C,0))
    f = {i:z for i,z in f.items() if z!=ZERO}
    h = {CONST:ONE}
    target = 1
    for _ in range(limit):
        h = times(h,f)
        target *= C
        if sum(map(norm,h.values())) < target:
            return True
    return False

def check(doc):
    U,q,k = read(doc)
    checked = 0
    # No way to specify a subset of permutations in a submitted example.
    for p in permutations(range(N)):
        R = residual([U[j] for j in p],q)
        if not excludes(R,k):
            return False,p
        checked += 1
    require(checked==40320,'incomplete enumeration')
    return True,None

if __name__=='__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('example.json')
    ok,p = check(json.loads(path.read_text()))
    if ok:
        print('Strict obstruction for every permutation. Independently replay before drawing conclusions.')
    else:
        print('INCONCLUSIVE. First ordering not excluded at given power:',p)
