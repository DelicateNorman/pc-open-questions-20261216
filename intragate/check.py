"""Recompute two FINITE diagnostics. Neither is the mean second Renyi entropy."""
from fractions import Fraction
from math import gcd
from exact import ratios,twirl
from strip import build,cut_by_flow,shortest
import json,sys

def require(ok,reason):
    if not ok:raise ValueError(reason)

def fields(pairs):
    d=dict(pairs)
    require(len(d)==len(pairs),"duplicate field")
    return d

def verify(r):
    require(type(r) is dict and set(r)=={'D','L','rank','Q_num','Q_den'},'schema')
    require(all(type(v) is int and v>0 for v in r.values()),'positive integers required')
    D,L=r['D'],r['L']
    require(D in (2,3) and 2<=L<=10 and L%2==0,'unsupported dimensions')
    p,q=r['Q_num'],r['Q_den']
    require(p<=q and gcd(p,q)==1,'expected reduced ratio <=1')
    T=2*L
    edges,c=build(L,T)
    k=cut_by_flow(edges,L)
    require(k==shortest(edges,c)==L//4+1,'geometry disagreement')
    require(r['rank']==D**k,'incorrect generic rank')
    direct=twirl(L,T,D,L//2)/twirl(L,T,D,0)
    require(direct==Fraction(p,q),'incorrect weighted purity ratio')
    x,y=ratios(L,T,D)
    require(x==y==direct,'partition sums disagree')

if __name__=='__main__':
    try:
        require(len(sys.argv)==2,'use python check.py sample.json')
        with open(sys.argv[1],encoding='utf8') as f:
            r=json.load(f,object_pairs_hook=fields)
        verify(r)
    except (ValueError,OSError,ArithmeticError,RecursionError) as e:
        sys.exit('REJECT: '+str(e))
    print('Verified finite generic rank and tilted purity only:',r)
