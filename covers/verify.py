"""Exact first-zero separator for a finite Ising lift. Python 3.10+, standard library."""
from collections import defaultdict
from math import comb
import json
import sys
from pathlib import Path


def require(valid, msg):
    if not valid:
        raise ValueError(msg)


def numbers(x, size):
    return type(x) is list and len(x)==size and all(type(a) is int for a in x)


def parse(data):
    require(type(data) is dict and set(data)=={'vertices','sheets','edges','separator'},
            'bad keys')
    n,m = data['vertices'],data['sheets']
    require(type(n) is type(m) is int and n>0 and m>0, 'bad sizes')
    cut = data['separator']
    require(numbers(cut,2) and min(cut)>0, 'need a positive rational separator')
    require(type(data['edges']) is list, 'bad edges')
    base,lift = [],[]
    neighbors = [set() for _ in range(n)]
    for e in data['edges']:
        require(type(e) is list and len(e)==5 and numbers(e[:4],4), 'bad edge')
        i,j,p,q,per = e
        require(0<=i<n and 0<=j<n and i!=j, 'edge endpoint or loop')
        require(0<p<q, 'tanh J must be strictly between 0 and 1')
        require(numbers(per,m) and sorted(per)==list(range(m)), 'not a sheet permutation')
        neighbors[i].add(j)
        neighbors[j].add(i)
        base.append((i,j,p,q))
        for s,t in enumerate(per):
            lift.append((i*m+s,j*m+t,p,q))
    todo,seen = [0],{0}
    while todo:
        for j in neighbors[todo.pop()]:
            if j not in seen:
                seen.add(j)
                todo.append(j)
    require(len(seen)==n, 'base is disconnected')
    return base,lift,cut


def high_temperature(edges):
    """Return integer coefficients of P(u), scaled by the product of denominators."""
    last = {v:i for i,e in enumerate(edges) for v in e[:2]}
    dp = {(0,0):1}
    for i,(v,w,p,q) in enumerate(edges):
        flip = (1<<v)|(1<<w)
        close = sum(1<<x for x in (v,w) if last[x]==i)
        nxt = defaultdict(int)
        for (mask,count),value in dp.items():
            for b,factor in ((mask,q),(mask^flip,p)):
                nxt[b & ~close,count+(b & close).bit_count()] += value*factor
        dp = nxt
    require(all(mask==0 and k%2==0 for mask,k in dp), 'parity invariant failed')
    return [(-1)**i * dp.get((0,2*i),0) for i in range(1+max(k for _,k in dp)//2)]


def position(poly, a,b):
    """Sign of tan^2(t_first)-a/b. Constant polynomial denotes t_first=pi/2."""
    degree = len(poly)-1
    # Coefficients in z of b^degree P((a-z)/b).
    shifted = [(-1)**j * sum(comb(i,j)*c*a**(i-j)*b**(degree-i)
                              for i,c in enumerate(poly) if i>=j)
               for j in range(degree+1)]
    if min(shifted)<0:
        return -1
    return 0 if shifted[0]==0 else 1


def compare(data):
    base,lift,cut = parse(data)
    g,h = (position(high_temperature(E),*cut) for E in (base,lift))
    if h>g:
        return 'STRICT REVERSAL: t_H > t_G'
    if h<g:
        return 'STRICT DECREASE: t_H < t_G'
    if g==0:
        return 'equal at separator; cover triviality not tested'
    return 'inconclusive: choose a different separator'


if __name__=='__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('cube.json')
    print(compare(json.loads(path.read_text())))
