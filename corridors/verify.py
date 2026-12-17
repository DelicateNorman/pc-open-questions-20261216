"""Exact lower bound for the two-mask initial law in finite.md."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json
import sys


def width(n,k):
    return k*(1+isqrt(n-1))


def larger(L,n):
    return Q(8*L+2-n,8*L+n)**2 if n<=L else Q(0)


def density(k,b):
    L=2**k
    area=Q(0)
    for j in range((k+1)//2,k+1):
        n=2**j
        side=max(0,n-8*width(n,k)-1-2*b)
        area+=(larger(L,n)-larger(L,2*n))*Q(side,n)**2
    return 1-area


def bound(k,m):
    L,H=2**k,2**m
    n=L//4
    p=density(k,isqrt(L))
    v=density(m,0)
    event=larger(L,L)*Q(L-3*n+1,L)*Q(width(L,k),L)
    if not (0<event<=p<=1 and 0<v<=1):
        raise ArithmeticError("geometry")
    # The baseline is iid minus with probability 1/8. Compare to each
    # segment being fully eligible for the smaller mask.
    variance=Q(20*H+1,n)
    both=event*(1-8*variance/v**2)
    mean=4*(Q(1,isqrt(n))+p*v)/v
    return v*(both-mean**2)/16

def verify(case):
    if type(case) is not dict or set(case)!={"k","m","power"}:
        raise ValueError("fields")
    k,m,power=(case[s] for s in ("k","m","power"))
    if not all(type(t) is int for t in (k,m,power)):
        raise ValueError("integer fields required")
    if not (64<=m<k<=384 and k%2==0 and m%2==0 and 0<=power<k):
        raise ValueError("domain")
    result=bound(k,m)
    if not result>Q(2**power,2**k):
        raise ValueError("insufficient lower bound")
    return int(result*2**k)


def distinct(pairs):
    if len(pairs)!=len(dict(pairs)):
        raise ValueError("duplicate key")
    return dict(pairs)


if __name__=="__main__":
    if len(sys.argv)>2:
        sys.exit("usage: verify.py [claim.json]")
    path=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).with_name("claim.json")
    try:
        case=json.loads(path.read_text(),object_pairs_hook=distinct)
        floor=verify(case)
    except (ValueError,ArithmeticError,OSError) as err:
        sys.exit("not certified: "+str(err))
    print("certified",case)
    print("floor of L times the lower-bound expression:",floor)
