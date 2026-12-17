"""Sufficient lower certificates for a finite window under every invariant Gibbs law."""
from fractions import Fraction as F
import argparse
import json
from math import isqrt
from pathlib import Path
import re

from rotation import forbidden, near


def rational(s):
    if type(s) is not str or not re.fullmatch(r"[0-9]{1,32}(/[1-9][0-9]{0,31})?",s):
        raise ValueError("expected rational string")
    return F(s)


def cos_lower(r):
    den=10**9
    k=isqrt(2*den**2)
    rho=((F(k,den)-1)/2,(F(k+1,den)-1)/2)
    d=max(abs(x*r-near(r)) for x in rho)
    return max(F(-1) if forbidden(r) else F(1,4),1-20*d*d)


def bounds(n):
    # Pair correlations and zero windows by bit masks.
    c=[None]+[cos_lower(r) for r in range(1,n)]
    v=[None]+[F(1,r*(1+isqrt(r-1))) if forbidden(r) else F(0) for r in range(1,n)]
    for w in range(1<<n):
        mask=(1<<n)-1-w
        z=(mask & (mask>>1) & (mask>>2) & (mask>>3) & (mask>>4)).bit_count()
        intensity=F(w.bit_count())
        energy=F(z)
        for r in range(1,n):
            count=(w & (w>>r)).bit_count()
            if count:
                intensity+=2*count*c[r]
                energy+=count*v[r]
        yield intensity/(n*n),energy


def verify(case):
    if type(case) is not dict or set(case)!={"length","inverse_temperature","weight","claim"}:
        raise ValueError("expected length, inverse_temperature, weight and claim")
    n=case["length"]
    b,t,a=[rational(case[k]) for k in ("inverse_temperature","weight","claim")]
    if type(n) is not int or not 5<=n<=16 or min(b,t,a)<=0 or a>1:
        raise ValueError("out of range")
    guaranteed=min(i+t*e for i,e in bounds(n))-t*7*n/(10*b)
    if guaranteed<a:
        raise ValueError("finite lower bound not certified")
    return n,b,guaranteed


def unique(items):
    if len(dict(items))!=len(items):
        raise ValueError("duplicate key")
    return dict(items)


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("file",type=Path,nargs="?",default=Path(__file__).with_name("window.json"))
    try:
        case=json.loads(cli.parse_args().file.read_text(),object_pairs_hook=unique)
        n,b,guaranteed=verify(case)
    except (ValueError,OSError) as e:
        cli.error(str(e))
    print("length",n,"inverse temperature",b,"finite intensity at least",guaranteed)
