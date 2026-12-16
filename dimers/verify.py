"""Exact checker of individual cellular torus examples. Python >= 3.10."""
import json
import sys
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path

def require(ok, message):
    if not ok:
        raise ValueError(message)

def vector(p):
    require(type(p) is list and len(p) == 2 and all(type(c) is int for c in p),
            'expected a pair of integers')
    return tuple(p)

def sub(p, q):
    return p[0]-q[0], p[1]-q[1]

def add(p, q):
    return p[0]+q[0], p[1]+q[1]

def det(p, q):
    return p[0]*q[1]-p[1]*q[0]

def torus(data):
    require(type(data) is dict and set(data) == {
        'black','white','lift','origin','direction','multiplicity'}, 'bad input fields')
    B, W, lifts = data['black'], data['white'], data['lift']
    require(type(lifts) is list and lifts, 'missing edges')
    d = list(map(vector, lifts))
    E = len(d)
    owner, successor = {}, {}
    for color, side in enumerate((B,W)):
        require(type(side) is list and side, 'missing vertices')
        for i, edges in enumerate(side):
            require(type(edges) is list and edges, 'empty vertex')
            for j, e in enumerate(edges):
                require(type(e) is int and 0 <= e < E and (color,e) not in owner,
                        'invalid or repeated edge id on one side')
                owner[color,e] = (color,i)
                successor[color,e] = edges[(j+1)%len(edges)]
    require(len(owner) == 2*E and len(B) == len(W), 'missing edge or unbalanced sides')
    # Tree potentials: subtract their coboundary to read fundamental cycle periods.
    root = (0,0)
    todo, potential = [root], {root:(0,0)}
    while todo:
        u = todo.pop()
        c, i = u
        for e in (B,W)[c][i]:
            v = owner[1-c,e]
            if v not in potential:
                potential[v] = (add if c == 0 else sub)(potential[u], d[e])
                todo.append(v)
    require(len(potential) == len(B)+len(W), 'disconnected map')
    pending, faces = set(owner), 0
    while pending:
        c,e = next(iter(pending))
        period = (0,0)
        while (c,e) in pending:
            pending.remove((c,e))
            period = (add if c == 0 else sub)(period, d[e])
            c = 1-c
            e = successor[c,e]
        require(period == (0,0), 'period around a face')
        faces += 1
    require(len(B)+len(W)-E+faces == 0, 'not genus one')
    periods = [sub(add(potential[owner[0,e]], d[e]), potential[owner[1,e]])
               for e in range(E)]
    require(gcd(*(det(u,v) for u,v in combinations(periods,2))) == 1,
            'periods do not generate the full lattice')
    return B,W,d,owner

def slice_matchings(data):
    B,W,d,owner = torus(data)
    a,v = map(vector, (data['origin'], data['direction']))
    require(gcd(*v) == 1, 'direction not primitive')
    m = data['multiplicity']
    require(type(m) is list and len(m) == len(d)
            and all(type(i) is int and i >= 0 for i in m), 'invalid multiplicities')
    degrees = {sum(m[e] for e in vertex) for vertex in B+W}
    require(len(degrees) == 1 and min(degrees) > 0, 'not a positive regular overlay')
    matches = []
    def visit(i, used, edges, h):
        if i == len(B):
            diff = sub(h,a)
            if det(diff,v) == 0:
                j = 0 if v[0] else 1
                matches.append((edges,diff[j]//v[j]))
            return
        for e in B[i]:
            w = owner[1,e]
            if w not in used:
                visit(i+1, used | {w}, edges+(e,), add(h,d[e]))
    visit(0,set(),(),(0,0))
    # The shift uses all matchings on the line, even ones not contained in m.
    start = min((i for _,i in matches), default=0)
    return [(e,i-start) for e,i in matches], tuple(m), degrees.pop()

def winding(matches, m, r):
    out = Counter()
    left = list(m)
    def choose(word):
        if len(word) == r:
            require(not any(left), 'incomplete overlay')
            out[word] += 1
            return
        for edges,i in matches:
            if all(left[e] for e in edges):
                for e in edges:
                    left[e] -= 1
                choose(word+(i,))
                for e in edges:
                    left[e] += 1
    choose(())
    return out

def elementary(poly):
    """Lexicographic triangular elimination. Keys are powers of e_1,...,e_r."""
    work, out = poly.copy(), {}
    while work:
        top = max(work)
        coeff = work[top]
        r = len(top)
        powers = tuple(a-b for a,b in zip(top,top[1:]+(0,)))
        require(min(powers) >= 0, 'non-symmetric input')
        out[powers] = coeff
        factor = Counter({(0,)*r:coeff})
        for j,power in enumerate(powers,1):
            for _ in range(power):
                nxt = Counter()
                for exp,value in factor.items():
                    for subset in combinations(range(r),j):
                        nxt[tuple(x+(i in subset) for i,x in enumerate(exp))] += value
                factor = nxt
        for exp,value in factor.items():
            work[exp] -= value
            if not work[exp]:
                del work[exp]
    return out

def analyze(data):
    matches,m,r = slice_matchings(data)
    return elementary(winding(matches,m,r))

if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('cube.json')
    terms = analyze(json.loads(path.read_text()))
    print('elementary basis, powers -> coefficient:', terms)
    negative = {k:v for k,v in terms.items() if v < 0}
    print('Negative coefficients:', negative or 'none in this instance')
