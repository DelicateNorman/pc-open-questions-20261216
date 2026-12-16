"""Exact Fourier witness for the exceptional quartic. Standard library."""
import json
from collections import Counter
from pathlib import Path
import sys

def check(text):
    a=json.loads(text)
    if not (type(a) is list and len(a)>=2 and
            all(type(c) is int for c in a) and a[0]==0):
        raise ValueError("supply [0, a1, ..., aK] with integer cosine coefficients")
    # Fourier coefficients of 2u when u=sum a_j cos(jx).
    coeff={i:a[abs(i)] for i in range(1-len(a),len(a)) if a[abs(i)]}
    W=Counter()
    dW=Counter()
    for i,x in coeff.items():
        for j,y in coeff.items():
            c=x*y*(j**4-i*j**3)
            W[i+j]+=c
            dW[i+j]+=c*(i**4+j**4)
    norm=sum(x*W[-i] for i,x in W.items())
    sign=sum(x*dW[-i] for i,x in W.items())
    if norm<=0 or sign>=0:
        raise ValueError("not a strict witness")
    return norm,sign

if __name__=='__main__':
    try:
        if len(sys.argv)!=2:
            raise ValueError("usage: python3 verify.py witness.json")
        norm,sign=check(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except (ValueError,RecursionError,OSError) as e:
        print('REJECT:',e)
        sys.exit(1)
    print('16 times mean W^2:',norm)
    print('16 times mean W DW[u4]:',sign)
