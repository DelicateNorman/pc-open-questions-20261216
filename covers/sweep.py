"""All 3-sheeted lifts of the cube at J=log 2, modulo explicit relabelings."""
from itertools import permutations, product
from math import comb, prod
from collections import Counter
import sys
from verify import parse, position, high_temperature

S = list(permutations(range(3)))
ID = S[0]
tree = [(v & (v-1),v) for v in range(1,8)]
edges = [(i,j) for i in range(8) for j in range(i+1,8) if (i^j).bit_count()==1]
chords = sorted(set(edges)-set(tree))
changes = [tuple(t ^ sum(((i>>p[k])&1)<<k for k in range(3)) for i in range(8))
           for p in S for t in range(8)]

def compose(f,g):
    return tuple(f[j] for j in g)

def inverse(p):
    return tuple(p.index(i) for i in range(3))

def wiring(word):
    return {**dict.fromkeys(tree, ID), **dict(zip(chords,word))}

def equivalent(word):
    perm = wiring(word)
    perm.update({(y,x):inverse(p) for (x,y),p in perm.items()})
    for a in changes:
        # At each new vertex label sheets by lifting tree paths in the old cover.
        tr = {0:ID}
        for x,y in tree:
            tr[y] = compose(perm[a[x],a[y]],tr[x])
        rep = [compose(inverse(tr[y]),compose(perm[a[x],a[y]],tr[x])) for x,y in chords]
        for s in S:
            yield tuple(compose(inverse(s),compose(p,s)) for p in rep)

def instance(word):
    perm = wiring(word)
    return dict(vertices=8,sheets=3,separator=[1,32],
                edges=[[i,j,3,5,list(perm[i,j])] for i,j in edges])

def spin(row,n):
    # Sum spin weights (q+p aligned, q-p opposite) conditioning on one bipartition.
    left = [i for i in range(n) if (i//(n//8)).bit_count()%2 == 0]
    right = {i:[] for i in range(n) if i not in left}
    for i,j,p,q in row:
        if i in right:
            i,j = j,i
        right[j].append((left.index(i),p,q))
    weights = []
    for terms in right.values():
        weights.append([(tuple(k for k,_,_ in terms),
                         prod(q+p*s for s,(_,p,q) in zip(signs,terms)),
                         prod(q-p*s for s,(_,p,q) in zip(signs,terms)))
                        for signs in product((1,-1), repeat=len(terms))])
    # Integer packing of a polynomial in a marker for the number of minus spins.
    width = n+prod(p+q for _,_,p,q in row).bit_length()
    mask = (1<<width)-1
    packed = 0
    factors = [(w[0][0],[u+(v<<width) for _,u,v in w]) for w in weights]
    for b in range(1<<len(left)):
        term = 1
        for (u,v,w),values in factors:
            term *= values[4*((b>>u)&1)+2*((b>>v)&1)+((b>>w)&1)]
        packed += term << (width*b.bit_count())
    A = [(packed>>(width*i)) & mask for i in range(n+1)]
    assert A == A[::-1] and A[0]==prod(p+q for _,_,p,q in row)
    # With k minus spins the field contributes (1-i y)^k (1+i y)^(n-k).
    out = []
    for d in range(n//2+1):
        c = (-1)**d * sum(a*sum((-1)**j*comb(k,j)*comb(n-k,2*d-j)
                                  for j in range(2*d+1)) for k,a in enumerate(A))
        assert c%(1<<n)==0
        out.append(c>>n)
    return out

def sturm(poly):
    from sympy import Poly, Rational, symbols, ZZ
    f = Poly.from_list(poly[::-1],gens=symbols('u'),domain=ZZ)
    edge = Rational(1,32)
    assert f.eval(edge) != 0
    return int(f.count_roots(0,edge))

def main(check_roots):
    assert len(tree)==7 and len(chords)==5 and len(set(changes))==48
    base,_,_ = parse(instance((ID,)*5))
    p = high_temperature(base)
    assert p==spin(base,8) and position(p,1,32)==1
    remaining = set(product(S,repeat=5))
    stats,orbits = Counter(),Counter()
    connected = set()
    counts = Counter()
    if check_roots:
        assert sturm(p)==0
    while remaining:
        word = min(remaining)
        group = set(equivalent(word))
        assert word in group and group<=remaining
        remaining -= group
        fixed = sum(all(perm[i]==i for perm in word) for i in range(3))
        assert fixed in (0,1,3)
        stats[fixed] += len(group)
        orbits[fixed] += 1
        _,lift,_ = parse(instance(word))
        q = high_temperature(lift)
        assert q==spin(lift,24)
        if fixed == 0:
            assert position(q,1,32)==-1
            connected.add(tuple(q))
        elif fixed == 1:
            # Nontrivial, disconnected lift: base plus a double cover.
            assert position(q,1,32)==-1
        else:
            cube = [0]*(3*len(p)-2)
            for i,j,k in product(range(len(p)), repeat=3):
                cube[i+j+k] += p[i]*p[j]*p[k]
            assert cube==q
        if check_roots:
            number = sturm(q)
            assert number == int(fixed!=3)
            counts[number] += 1
    assert stats == {0:7682,1:93,3:1}
    print('normalized assignments by fixed sheets',dict(stats))
    print('orbits by fixed sheets',dict(orbits))
    print('distinct connected polynomials',len(connected))
    print('integer parity DP and spin sums agree in all',sum(orbits.values()),'orbits')
    print('all nontrivial lifts straddle 1/32 with base')
    if check_roots:
        print('Sturm counts in [0,1/32]: base 0; lift orbits by count',dict(counts))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    main('--sturm' in sys.argv)
