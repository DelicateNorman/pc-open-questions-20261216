"""Exact calibration for the three-qubit antipodal problem. No floating point."""
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
from fractions import Fraction
import json
from verify import N, ZERO, ONE, CONST, mul, add, bar, norm, read, residual, coeff, excludes, check, times

def cycle_type(p):
    seen = set()
    sizes = []
    for root in range(N):
        if root in seen:
            continue
        x,size = root,0
        while x not in seen:
            seen.add(x)
            size += 1
            x = p[x]
        sizes.append(size)
    return tuple(sorted(sizes,reverse=True))

def cycles():
    reps = {}
    counts = Counter()
    for p in permutations(range(N)):
        key = cycle_type(p)
        reps.setdefault(key,p)
        counts[key] += 1
    assert len(reps)==22 and sum(counts.values())==40320
    obstructed = 0
    for key,p in reps.items():
        impossible = key.count(1)==1 or key in ((5,3),(5,1,1,1))
        V = [[ONE if j==col else ZERO for j in range(N)] for col in p]
        r = residual(V,1)
        if impossible:
            assert excludes(r,5)
            obstructed += counts[key]
            print('fixed-row obstruction',key,counts[key])
        else:
            # Polynomial construction, independent of the Fourier calculation.
            # A cycle of length d contributes t^d - phase.
            m = Counter(key)
            factors = []
            for d in list(m):
                if d%2==0:
                    factors += [(d,1)]*m[d]
                    m[d] = 0
            if m[3]%2==1:
                assert m[1]>=3
                # Three singles can be the three cube roots of -1.
                factors.extend([(3,1),(3,-1)])
                m[3] -= 1
                m[1] -= 3
            for d,n in m.items():
                assert n%2==0
                factors += [(d,1),(d,-1)]*(n//2)
            poly = [1]
            for d,a in factors:
                poly = [u-a*v for u,v in zip([0]*d+poly, poly+[0]*d)]
            assert len(poly)==9 and not any(poly[1::2])
            assert not excludes(r,1)
    print('permutations by fixed-order solvability:',40320-obstructed,'yes,',obstructed,'no')

def direct(V,q):
    # Expand the principal-minor formula independently using traces of
    # powers and Newton identities. Here only the integer input V is used.
    a = [V[i][i] for i in range(N)]
    assert coeff(V,q,1)=={tuple(int(i==j) for j in range(1,N)):mul((q*q,0),x)
                          for i,x in enumerate(a) if x!=ZERO}
    c = defaultdict(lambda:ZERO)
    for i,j,k in product(range(N),repeat=3):
        ex = tuple((i,j,k).count(h) for h in range(1,N))
        z = mul(a[i],mul(a[j],a[k]))
        z = add(z,mul((-3,0),mul(a[i],mul(V[j][k],V[k][j]))))
        z = add(z,mul((2,0),mul(V[i][j],mul(V[j][k],V[k][i]))))
        c[ex] = add(c[ex],z)
    assert {i:z for i,z in c.items() if z!=ZERO}=={i:mul((6,0),z) for i,z in coeff(V,q,3).items()}

def dense():
    v = [(i+1,2*i-5) for i in range(N)]
    q = sum(a*a+b*b for a,b in v)
    U = [[add((q*int(i==j),0),mul((-2,0),mul(x,bar(y))))
          for j,y in enumerate(v)] for i,x in enumerate(v)]
    V = [U[i] for i in (3,2,0,4,1,7,5,6)]
    doc = dict(power=1, den=q, rows=[[list(z) for z in row] for row in V])
    direct(*read(doc)[:2])
    assert all(x!=ZERO for row in V for x in row)
    # Evaluate Fourier norm-square independently at Gaussian unit phases.
    R = residual(V,q)
    for phase in [(1,)*8, (1,2,3,1,0,1,0,3), (0,2,1,1,3,3,0,0)]:
        units = (ONE,(0,1),(-1,0),(0,-1))
        val = ZERO
        for e,z in R.items():
            angle = sum(i*(j-phase[0]) for i,j in zip(e,phase[1:]))
            val = add(val,mul(z,units[angle%4]))
        W = [[mul(z,units[a]) for z in row] for a,row in zip(phase,V)]
        S = 0
        for r in (1,3):
            total = ZERO
            for z in coeff(W,q,r).values():
                total = add(total,z)
            S += mul(total,bar(total))[0]
        assert val==(S,0)
    print('dense complex test: all trace coefficients and three residual evaluations agree')

def example():
    doc = json.loads(Path(__file__).with_name('example.json').read_text())
    V,q,k = read(doc)
    direct(V,q)
    r = residual(V,q)
    C = sum(map(norm,r.values()))
    f = {i:(-a,-b) for i,(a,b) in r.items()}
    f[CONST] = add(f[CONST],(C,0))
    ratios = (Fraction(sum(map(norm,f.values())),C),
              Fraction(sum(map(norm,times(f,f).values())),C*C))
    assert ratios[0]>1 and ratios[1]<1 and not excludes(r,1) and excludes(r,k)
    print('example: norm ratios at powers 1 and 2',*ratios)
    V2 = [V[i] for i in (3,4,5,6,0,1,2,7)]
    assert all(V2[i][j]==ZERO for i,j in product(range(N),repeat=2) if (i<4)==(j<4))
    assert not residual(V2,q)
    assert check(doc)[0] is False
    for bad in (dict(doc,power=0), dict(doc,den=q+1), dict(doc,perms=[[0]*N]),
                dict(doc,rows=doc['rows'][:7]), dict(doc,den=float(q))):
        try:
            check(bad)
        except ValueError:
            continue
        raise AssertionError('invalid certificate not rejected')
    print('other ordering works; whole matrix correctly not ruled out; 5 bad inputs rejected')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    cycles()
    dense()
    example()
