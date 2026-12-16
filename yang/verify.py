"""Exact counterexample test. JSON [m, X, Y]; see README.md. No floating point."""
from fractions import Fraction
from math import comb
import json
import sys

def need(ok,reason):
    if not ok:
        raise ValueError(reason)

def shape(rows,m):
    need(type(rows) is list and rows, "expected a nonempty row list")
    terms={}
    size=None
    for row in rows:
        need(type(row) is list and len(row)==3, "expected [indices, real, imaginary]")
        I,r,s=row
        need(type(I) is list and len(I)>0 and len(I)%2==0, "positive even degree required")
        need(all(type(i) is int and 0<=i<2*m for i in I), "invalid orbital")
        need(all(i<j for i,j in zip(I,I[1:])), "indices must increase strictly")
        need(type(r) is int and type(s) is int and (r or s), "nonzero Gaussian integer required")
        key=tuple(I)
        need(key not in terms, "duplicate coefficient")
        if size is None:
            size=len(I)
        need(size==len(I), "mixed degrees")
        terms[key]=(r,s)
    return size//2,terms

def square(x):
    return sum(r*r+s*s for r,s in x.values())

def wedge(x,y):
    out={}
    for I,(a,b) in x.items():
        for J,(c,d) in y.items():
            if not set(I).isdisjoint(J):
                continue
            sign=(-1)**sum(i>j for i in I for j in J)
            k=tuple(sorted(I+J))
            u,v=out.get(k,(0,0))
            out[k]=u+sign*(a*c-b*d),v+sign*(a*d+b*c)
    return out

def evaluate(data):
    need(type(data) is list and len(data)==3,"expected [m, X, Y]")
    m,x,y=data
    need(type(m) is int and m>=3,"m must be an integer at least three")
    a,X=shape(x,m)
    b,Y=shape(y,m)
    need(a+b<m,"require positive complementary degree")
    actual=Fraction(square(wedge(X,Y)),square(X)*square(Y))
    target=Fraction(comb(a+b,a)*comb(m-b,a),comb(m,a))
    return actual,target

def judge(text):
    a,b=evaluate(json.loads(text))
    return a>b, f'squared ratio {a}; conjectured upper bound {b}'

if __name__=='__main__':
    from pathlib import Path
    try:
        need(len(sys.argv)==2,"usage: python3 verify.py candidate.json")
        passed,msg=judge(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except (ValueError,OSError,RecursionError) as e:
        print('INVALID:',e)
        sys.exit(2)
    print('STRICT COUNTEREXAMPLE:' if passed else 'NO VIOLATION:',msg)
    sys.exit(0 if passed else 1)
