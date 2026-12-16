"""Boundary, malformed-input and independent nonuniform tests."""
from itertools import product
from math import prod
from verify import compare, high_temperature, parse, position

def brute(n,edges):
    # Expand the entire spin sum with integer edge factors q+p*s_i*s_j.
    result = [0]*(1+n//2)
    for spins in product((-1,1), repeat=n):
        f = [1]
        for s in spins:
            f = [a+s*b for a,b in zip(f+[0],[0]+f)]
        weight = prod(q+p*spins[i]*spins[j] for i,j,p,q in edges)
        for j in range(len(result)):
            result[j] += weight*f[2*j]*(-1)**j
    assert all(c%(1<<n)==0 for c in result)
    return [c>>n for c in result]

def main():
    # Synthetic positive-root controls, including repeated roots and coincidence.
    # (1-u)(2-u)(3-u): after two roots a single value alone can be misleading.
    assert position([6,-11,6,-1],5,2)==-1
    assert position([6,-11,6,-1],2,1)==-1
    assert position([1,-2,1],1,1)==0 and position([1],10,1)==1
    d = dict(vertices=2,sheets=2,separator=[5,3],
             edges=[[0,1,1,3,[0,1]],[0,1,1,3,[1,0]]])
    g,h,_ = parse(d)
    assert high_temperature(g)==[10,-6] and high_temperature(h)==[82,-156,18]
    assert compare(d).startswith('STRICT DECREASE')
    assert compare(dict(d,separator=[1,100])).startswith('inconclusive')
    # Both parallel edges swap sheets: still a disjoint union of two copies.
    trivial = dict(d,edges=[d['edges'][1]]*2)
    assert compare(trivial).startswith('equal')
    assert compare(dict(vertices=1,sheets=3,edges=[],separator=[1,1])).startswith('inconclusive')
    for obj in (dict(d,vertices=3),dict(d,sheets=0),dict(d,separator=[-1,7]),
                dict(d,separator=[1,0]),dict(d,edges=[[0,0,1,2,[0,1]]]),
                dict(d,edges=[[0,1,1,3,[1,1]]]),dict(d,edges=[[0,1,1,1,[0,1]]]),
                dict(d,edges=[[0,1,0,3,[0,1]]]),dict(d,edges=[[0,1,1,2,[True,0]]])):
        try:
            compare(obj)
        except ValueError:
            continue
        raise AssertionError('invalid input accepted')
    tests = 0
    for flip in product(([0,1],[1,0]),repeat=5):
        weighted = dict(vertices=4,sheets=2,separator=[1,2],
                        edges=[[*edge,p,p+2,perm] for p,(edge,perm) in
                               enumerate(zip([(0,1),(1,2),(2,0),(2,3),(1,2)],flip),1)])
        base,lift,_ = parse(weighted)
        for n,row in ((4,base),(8,lift)):
            assert high_temperature(row)==brute(n,row)
            tests += 1
    print('direct nonuniform spin comparisons',tests)
    print('9 malformed inputs rejected; exact hits, multiple roots, trivial covers and inconclusive cases checked')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    main()
