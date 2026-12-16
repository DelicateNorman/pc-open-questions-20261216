"""Finite checks of the arc criterion, not a Brownian path simulator."""
from fractions import Fraction as F
from itertools import combinations, pairwise, permutations, product

def stack(walk):
    out = []
    for v in walk:
        if v in out:
            del out[out.index(v)+1:]
        else:
            out.append(v)
    return tuple(out)

def check(walk, arc):
    # On an embedded graph, individual (unoriented) open edges have no
    # intersections. Each edge traversal has unit duration.
    if arc[0] != walk[0] or arc[-1] != walk[-1] or len(set(arc)) != len(arc):
        return False
    last = {v:2*i for i,v in enumerate(walk)}
    mid = {frozenset(e):2*i+1 for i,e in enumerate(pairwise(walk))}
    return all(p in last and q in last and
               last[p] < mid.get(frozenset((p,q)), -1) < last[q]
               for p,q in pairwise(arc))

def exhaustive():
    words = tested = 0
    for n in range(2,9):
        for w in product(range(4), repeat=n):
            if w[0] == w[-1] or any(a == b for a,b in pairwise(w)):
                continue
            words += 1
            accepted = []
            for k in range(3):
                for inside in permutations(set(range(4)) - {w[0], w[-1]}, k):
                    candidate = (w[0], *inside, w[-1])
                    tested += 1
                    if check(w, candidate):
                        accepted.append(candidate)
            assert accepted == [stack(w)]
    print('abstract graph words, candidate arcs, rejected:', words, tested, tested-words)
    # Endpoints alone pass a last-time test here but the old direct edge fails.
    assert not check('ABACB', 'AB') and check('ABACB', 'ACB')
    assert not check('ABACB', 'ABACB')
    assert not check('ABC', 'AC') and not check('ABC', 'CB')

O, D, R = (F(0), F(0)), (F(3,4), F(0)), (F(1), F(0))

def arm(n, sign):
    return (F(1, 2**n), F(sign, 2**(n+1)))

def example(N, sign):
    A = [None] + [arm(n,1) for n in range(1,N+1)]
    B = [None] + [arm(n,-1) for n in range(1,N+1)]
    path = [O, A[N]] if sign == 1 else [O, B[N], A[N]]
    for n in range(N,1,-1):
        path.extend([A[n-1], B[n], B[n-1], A[n-1]])
    path.extend([D, B[1], D, R])
    return tuple(path)

def turn(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

def dot(a,b,c):
    return sum((x-z)*(y-z) for x,y,z in zip(a,b,c))

def embedded(walk):
    assert all(x*x+y*y < 1 for x,y in walk[:-1]) and walk[-1] == R
    edges = set(tuple(sorted(e)) for e in pairwise(walk))
    for a,b in edges:
        assert a != b
        for p in set(walk) - {a,b}:
            assert turn(a,b,p) or dot(a,b,p) > 0
    for (a,b),(c,d) in combinations(edges,2):
        assert turn(a,b,c)*turn(a,b,d) >= 0 or turn(c,d,a)*turn(c,d,b) >= 0

def dist2(p,a,b):
    if dot(p,b,a) <= 0:
        return dot(p,p,a)
    if dot(p,a,b) <= 0:
        return dot(p,p,b)
    return turn(a,b,p)**2/dot(b,b,a)

def stress():
    for N in (2,3,4,6,9,15,24,32):
        for sign in (1,-1):
            walk = example(N,sign)
            embedded(walk)
            want = (O, *(arm(i,sign) for i in range(N,0,-1)), D, R)
            assert stack(walk) == want and check(walk, want)
            wrong = (O, *(arm(i,-sign) for i in range(N,0,-1)), D, R)
            assert not check(walk, wrong)
            assert min(dist2(arm(1,-sign),p,q) for p,q in pairwise(want)) == F(1,8)
    print('16 polygonal inputs: stack and last visits agree, other arm rejected.')
    print('Squared distance from opposite bend to erased path = 1/8 at every depth.')
    print('At depth 32 the inputs differ only up to time 2^-32.')

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    exhaustive()
    stress()
