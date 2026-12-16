"""Independent calibration on Pylyavskyy's cube, standard library only."""
from collections import Counter, defaultdict
from copy import deepcopy
from itertools import combinations, permutations, product
import json
from math import prod
from pathlib import Path
import verify as V

cube = json.loads(Path(__file__).with_name('cube.json').read_text())

def reference():
    # Construct both 4-cycles and rungs geometrically; enumerate edge subsets.
    edges = [(4*j+i, 4*j+(i+1)%4) for j in range(2) for i in range(4)]
    edges += [(i, i+4) for i in range(4)]
    out = {}
    for subset in combinations(range(12),4):
        if len({v for i in subset for v in edges[i]}) == 8:
            mask = tuple(int(i in subset) for i in range(12))
            out[mask] = (mask[7]-mask[3], mask[11]-mask[8])
    assert Counter(out.values()) == Counter({(0,0):5, (1,0):1, (-1,0):1, (0,1):1, (0,-1):1})
    return out

def grid(poly, basis, r):
    # Each variable has degree <=2 on the left; check the same bound on the right.
    assert all(sum(p) <= 2 for p in basis)
    for xs in product(range(3), repeat=r):
        es = [1]+[0]*r
        for x in xs:
            for j in range(r,0,-1):
                es[j] += x*es[j-1]
        evaluate = lambda f, values: sum(c*prod(a**b for a,b in zip(values,p))
                                         for p,c in f.items())
        assert evaluate(poly, xs) == evaluate(basis, es[1:])

def cube_sweep():
    ref = reference()
    cases = nonzero = 0
    distinct = set()
    for r in range(1,6):
        horizontal, vertical, diagonal = (defaultdict(Counter) for _ in range(3))
        keys = set()
        for walk in product(ref,repeat=r):
            m = tuple(map(sum,zip(*walk)))
            keys.add(m)
            xy = [ref[w] for w in walk]
            if all(y==0 for x,y in xy):
                horizontal[m][tuple(x+1 for x,y in xy)] += 1
            if all(x==0 for x,y in xy):
                vertical[m][tuple(y+1 for x,y in xy)] += 1
            if all(x+y==1 for x,y in xy):
                diagonal[m][tuple(x for x,y in xy)] += 1
        for a,v,table in [([0,0],[1,0],horizontal), ([0,0],[0,1],vertical),
                          ([0,1],[1,-1],diagonal)]:
            sample = dict(cube,origin=a,direction=v)
            matches,_,_ = V.slice_matchings(sample)
            for m in keys:
                cases += 1
                poly = V.winding(matches,m,r)
                assert poly == table.get(m,{})
                if not poly:
                    continue
                nonzero += 1
                basis = V.elementary(poly)
                assert min(basis.values()) > 0
                signature = tuple(sorted(poly.items()))
                if signature not in distinct:
                    grid(poly,basis,r)
                    distinct.add(signature)
    print('cube: 9 matchings; 1-5 colors; 3 lines; overlay-line cases',cases,
          'nonempty',nonzero,'distinct nonzero polynomials',len(distinct))

def honeycomb():
    B,W,d = [],[],[]
    def edge(i,j,k):
        return 3*((i%3)+3*(j%4))+k
    for j in range(4):
        for i in range(3):
            B.append([edge(i,j,k) for k in range(3)])
            W.append([edge(i,j,0), edge(i-1,j,1), edge(i,j-1,2)])
            d.extend([[0,0],[int(i==2),0],[0,int(j==3)]])
    sample = dict(black=B,white=W,lift=d,multiplicity=[1]*36,
                  origin=[0,1],direction=[1,0])
    matches,m,r = V.slice_matchings(sample)
    assert Counter(i for _,i in matches) == {0:3,1:48,2:30}
    poly = V.winding(matches,m,r)
    # Independent edge colorings, with winding computed by step counts
    # rather than seam labels or the list of perfect matchings.
    colors = [set() for _ in range(12)]
    H, K = [0]*3,[0]*3
    ref = Counter()
    def color(b):
        if b == 12:
            assert all(x%3 == 0 for x in H) and all(y%4 == 0 for y in K)
            if K == [4,4,4]:
                ref[tuple(x//3 for x in H)] += 1
            return
        targets = (b, 3*(b//3)+(b+1)%3, (b+3)%12)
        for p in permutations(range(3)):
            pairs = list(zip(targets,p))
            if any(c in colors[v] for v,c in pairs):
                continue
            for v,c in pairs:
                colors[v].add(c)
            H[p[1]] += 1
            K[p[2]] += 1
            color(b+1)
            H[p[1]] -= 1
            K[p[2]] -= 1
            for v,c in pairs:
                colors[v].remove(c)
    color(0)
    assert ref == poly
    basis = V.elementary(poly)
    assert basis == {(0,2,0):6,(1,0,1):72}
    grid(ref,basis,3)
    print('3 by 4 honeycomb: slice 3 + 48t + 30t^2; valid triples', sum(ref.values()))
    print('direct edge colors and matching enumeration agree:', basis)

def test_failures():
    # Deliberately Schur-positive but not elementary-positive; no graph claimed.
    fake = Counter({(1,1,1):2})
    fake.update(permutations((0,1,2)))
    assert V.elementary(fake) == {(1,1,0):1,(0,0,1):-1}
    grid(fake,V.elementary(fake),3)
    errors = []
    def reject(sample):
        try:
            V.analyze(sample)
        except ValueError as e:
            errors.append(str(e))
        else:
            raise AssertionError('accepted invalid data')
    reject(dict(cube,direction=[2,0]))
    reject(dict(cube,direction=[0,0]))
    reject(dict(cube,multiplicity=[1]*11+[0]))
    reject(dict(cube,multiplicity=[-1]*12))
    reject(dict(cube,lift=[[2*x,y] for x,y in cube['lift']]))
    altered = deepcopy(cube)
    altered['lift'][0][0] = 1
    reject(altered)
    altered = deepcopy(cube)
    altered['black'][0][1] = 0
    reject(altered)
    altered = dict(deepcopy(cube),lift=[[0,0]]*12)
    altered['black'][0].reverse()
    reject(altered)
    doubled = {side:cube[side]+[[i+12 for i in row] for row in cube[side]]
               for side in ('black','white')}
    reject(dict(cube,**doubled,lift=cube['lift']*2,multiplicity=[1]*24))
    print('negative control s_21: coefficient of e_3 = -1; invalid inputs rejected:',len(errors))
    print('reasons:',sorted(set(errors)))

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    assert V.analyze(cube) == {(1,1,0):1,(0,0,1):9}
    assert V.analyze(dict(cube,origin=[0,2])) == {}
    # Only the central matching fits m; the index still starts at the global minimum.
    overlay = [3,0]*4+[0]*4
    assert V.analyze(dict(cube,multiplicity=overlay)) == {(0,0,1):1}
    cube_sweep()
    honeycomb()
    test_failures()
