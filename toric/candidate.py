"""Exact center test for a proposed intermediate polynomial cubic (not its origin)."""
import json
from itertools import combinations
from math import prod
from pathlib import Path
import sys
from sympy import QQ
from sympy.polys.matrices import DomainMatrix
from lattice import demand

def cubic_test(text):
    d=json.loads(text)
    demand(type(d) is list and len(d)==3,'expected [n,terms,claimed N3]')
    n,terms,claim=d
    demand(type(n) is int and n>=3 and type(terms) is list,'bad dimension or term list')
    demand(type(claim) is int and 0<claim<n-1,'not an intermediate claim')
    K=QQ.frac_field(*(f'z{i}' for i in range(n)))
    tensor={}
    for row in terms:
        demand(type(row) is list and len(row)==5,'expected [i,j,k,exponents,c]')
        i,j,k,e,c=row
        demand(all(type(t) is int for t in (i,j,k,c)) and 0<=i<=j<=k<n,'index or coefficient')
        demand(type(e) is list and len(e)==n and all(type(t) is int and t>=0 for t in e),'exponents')
        tensor[i,j,k]=tensor.get((i,j,k),K.zero)+c*prod(z**t for z,t in zip(K.gens,e))
    def F(i,j,k):
        return tensor.get(tuple(sorted((i,j,k))),K.zero)
    def rank(rows):
        mat={a:{b:v for b,v in enumerate(row) if v} for a,row in enumerate(rows)}
        return DomainMatrix.from_dod(mat,(len(rows),len(rows[0])),K).rank()
    demand(rank([[F(i,j,k) for j in range(n) for k in range(j,n)] for i in range(n)])==n,
           'cubic is not concise')
    rows=[]
    for k in range(n):
        for i,j in combinations(range(n),2):
            row=[K.zero]*(n*n)
            for s in range(n):
                row[s*n+i]=F(s,j,k)
                row[s*n+j]=-F(i,s,k)
            rows.append(row)
    value=n*n-rank(rows)-1
    demand(value==claim,'incorrect generic count')
    return value

if __name__=='__main__':
    try:
        demand(len(sys.argv)==2,'usage: python3 candidate.py cubic.json')
        m=cubic_test(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except (OSError,ValueError,RecursionError) as err:
        print('REJECT:',err)
        sys.exit(1)
    print('Intermediate algebraic count:',m,'| toric origin NOT verified')
