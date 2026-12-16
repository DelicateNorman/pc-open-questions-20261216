"""Independent monomial integration. Reads the same trial, not verify.py."""
from collections import defaultdict
from fractions import Fraction as F
import json
from math import comb,factorial
from pathlib import Path
import sys

def require(x):
    if not x:
        raise ValueError('failed check')

def direct(a):
    # Rodrigues expansion of the standard Laguerre polynomial L_j.
    poly = defaultdict(F)
    for j,coef in enumerate(a,1):
        for k in range(j+1):
            poly[k] += F(coef*(-1)**k*comb(j,k),factorial(k))
    mean = sum(v*factorial(k) for k,v in poly.items())
    require(mean == 0)
    v = energy = F(0)
    for i,x in poly.items():
        for j,y in poly.items():
            v += x*y*factorial(i+j)
            if i and j:
                energy += x*y*i*j*factorial(i+j-2)
    require(v > 0 and 4*energy > v)
    return energy/v

def replay(text):
    row = json.loads(text)
    require(type(row) is list and len(row)==3)
    a,d,t = row
    for line in row:
        require(isinstance(line,list) and all(type(z) is int for z in line))
    require(len(d)==len(t)==2 and d[1]>0 and t[1]>0 and t[0]>0)
    r = direct(a)
    require(r == F(*d) and r-F(1,4) < F(*t))
    return r

if __name__ == '__main__':
    try:
        require(len(sys.argv)==2)
        r = replay(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except (ValueError,OSError,RecursionError) as e:
        print('REJECT:',e)
        sys.exit(1)
    print('MONOMIAL INTEGRATION:',r)
