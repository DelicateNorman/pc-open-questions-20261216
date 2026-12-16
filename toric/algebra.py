"""Prove the upper extreme via exact quadratic relations and associativity.

All polynomials are over Z. Row operations preserve consequences over the
rational function field. No interpolation and no test for 'small' numbers.
"""
from collections import Counter
from functools import reduce
from itertools import combinations_with_replacement as pairs
from flint import fmpz_mpoly_ctx, nmod_mat
from lattice import ORIGIN, add, demand, lattice, pivots

C=fmpz_mpoly_ctx.get(tuple('abcdef'))
ONE=C.constant(1)
ZERO=C.constant(0)

def equations(X,reverse,unit):
    V,T=lattice(X,2)
    order=list(reversed(V)) if reverse else V
    dep=[order[i] for i in pivots(nmod_mat(list(zip(*order)),1000003))]
    demand(len(dep)==4,'dependent gauge')
    coords=[v for v in V if v not in dep]
    coords.insert(0,coords.pop(unit))
    weights=[ONE if v in dep else C.gen(coords.index(v)) for v in V]

    keys=sorted({add(x,y) for x in T for y in V+[ORIGIN]})
    D={x:j for j,x in enumerate(keys)}
    d=len(D)
    rows=[]
    for x in T:
        group=[{D[x]:ONE},{},{},{},{}]
        for a,y in zip(weights,V):
            k=D[add(x,y)]
            group[0][k]=-a
            for i,t in enumerate(y):
                if t:
                    group[i+1][k]=a*t
        rows.extend(group)
    # Extra coordinates for the 21 marked products t_0 X_i X_j.
    for j,(x,y) in enumerate(pairs(coords,2)):
        rows.append({d+j:ONE,D[add(x,y)]:-ONE})
    return rows,d

def primitive(row):
    r={i:x for i,x in row.items() if x}
    if not r:
        return r
    g=min(r.values(),key=len)
    for x in r.values():
        if g.is_constant() and abs(int(g.leading_coefficient()))==1:
            return r
        g=g.gcd(x)
    return {i:x/g for i,x in r.items()}

def cancel(row,pivot,j):
    a,b=row[j],pivot[j]
    z=row.copy() if b==ONE else {k:b*x for k,x in row.items()}
    for k,x in pivot.items():
        z[k]=z.get(k,ZERO)-a*x
    return primitive(z)

def rules(rows,d,cap):
    # Eliminate the unmarked variables first. Dropping a large equation
    # only weakens this test. Success requires all 15 independent pivots.
    chosen=[]
    while True:
        rows=[r for r in rows if r and sum(map(len,r.values()))<=cap]
        count=Counter(j for r in rows for j in r)
        best=None
        for i,r in enumerate(rows):
            terms=sum(map(len,r.values()))
            for j,x in r.items():
                if d<=j<d+6:
                    continue
                score=(int(j>=d),(terms-1)*(count[j]-1)*len(x),
                       len(r)*len(x),len(x),j,i)
                if best is None or best>score:
                    best=score
        if best is None:
            break
        j,i=best[-2:]
        pivot=rows.pop(i)
        if j>=d:
            demand(min(pivot)>=d,'unfinished elimination')
            chosen.append((j,pivot))
        rows=[cancel(r,pivot,j) if j in r else r for r in rows]
    demand(len(chosen)==15,'incomplete quadratic basis')
    solved={}
    for j,r in reversed(chosen):
        for k,e in solved.items():
            if k in r:
                r=cancel(r,e,k)
        demand(r.get(j) and all(k==j or d<=k<d+6 for k in r),'wrong pivot')
        solved[j]=r
    demand(sorted(solved)==list(range(d+6,d+21)),'missing pivot')
    return [[r.get(k,ZERO) for k in [j]+list(range(d,d+6))] for j,r in sorted(solved.items())]

def multiply(relations):
    def lcm(a,b):
        return a*(b/a.gcd(b))
    q=reduce(lcm,(r[0] for r in relations))
    demand(bool(q),'zero denominator')
    table={(i,0):[q if i==j else ZERO for j in range(6)] for i in range(6)}
    for (i,j),row in zip(pairs(range(1,6),2),relations):
        factor=-(q/row[0])
        table[i,j]=[x*factor for x in row[1:]]
    for (i,j),row in list(table.items()):
        table[j,i]=row
    return table

def associative(T):
    # Unordered triples suffice by commutativity. Skip the unit and
    # repeated comparisons, but check every distinct bracketing.
    def triple(i,j,k):
        return [sum(T[i,j][s]*T[s,k][h] for s in range(6)) for h in range(6)]
    for i,j,k in pairs(range(1,6),3):
        if i==k:
            continue
        a=triple(i,k,j)
        if i!=j and triple(j,k,i)!=a:
            return False
        if j!=k and triple(i,j,k)!=a:
            return False
    return True

def verify_five(X,reverse,unit,cap):
    demand(type(reverse) is bool and type(unit) is int and 0<=unit<6,'bad basis')
    demand(type(cap) is int and 1<=cap<=100000,'bad size cap')
    Q=rules(*equations(X,reverse,unit),cap)
    demand(associative(multiply(Q)),'associativity failed')
    return 5
