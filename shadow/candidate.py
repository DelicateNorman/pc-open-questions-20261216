"""Exact circuit counterexample checker for the two-sided shadow score."""
from fractions import Fraction
from itertools import product
from math import prod
import json
import sys

def require(test,message):
    if not test:
        raise ValueError(message)

def optimum(k):
    return (3*5**k+(3**k-6 if k%2 else 2-3**k))//4

def bits(word):
    x=z=0
    for p in word:
        x=2*x+int(p in 'XY')
        z=2*z+int(p in 'ZY')
    return x,z

def circuit(data):
    require(type(data) is list and len(data)==2,'expected [k, gates]')
    k,gates=data
    require(type(k) is int and k>=1 and type(gates) is list,'invalid k or gates')
    turns=[]
    for row in gates:
        require(type(row) is list and len(row)==3,'expected [word, a, b]')
        p,a,b=row
        require(type(p) is str and len(p)==k and set(p)<=set('IXYZ'),'invalid Pauli')
        require(type(a) is int and type(b) is int and (a or b),'nonzero integer pair required')
        x,z=bits(p)
        turns.append((x,z,a*a-b*b,2*a*b,a*a+b*b))
    return k,turns

def propagate(input_key,turns):
    current={input_key:1}
    for u,v,c,s,d in turns:
        out={}
        for (x,z),amp in current.items():
            vu=(v&x).bit_count()
            if (vu+(u&z).bit_count())%2==0:
                out[x,z]=out.get((x,z),0)+amp*d
                continue
            out[x,z]=out.get((x,z),0)+amp*c
            X,Z=u^x,v^z
            # i P(u,v)P(x,z) = i^phase P(X,Z), with Hermitian Paulis.
            phase=(1+(u&v).bit_count()+(x&z).bit_count()-(X&Z).bit_count()+2*vu)%4
            require(phase in (0,2),'phase error')
            out[X,Z]=out.get((X,Z),0)+amp*s*(1-phase)
        current={p:t for p,t in out.items() if t}
    return current

def score(data):
    k,turns=circuit(data)
    denom=prod(t[-1] for t in turns)**2
    total=0
    for inp in product('XYZ',repeat=k):
        final=propagate(bits(inp),turns)
        require(sum(a*a for a in final.values())==denom,'column norm mismatch')
        require((0,0) not in final,'unexpected identity')
        total+=sum(a*a*3**(k-(x|z).bit_count()) for (x,z),a in final.items())
    return Fraction(total,denom)

def judge(text):
    data=json.loads(text)
    s=score(data)
    target=optimum(data[0])
    return s>target, f'score {s}; Clifford optimum {target}'

if __name__=='__main__':
    from pathlib import Path
    try:
        require(len(sys.argv)==2,'usage: python3 candidate.py circuit.json')
        success,details=judge(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except (ValueError,RecursionError,OSError) as e:
        print('INVALID:',e)
        sys.exit(2)
    print('STRICT COUNTEREXAMPLE:' if success else 'NO VIOLATION:',details)
    sys.exit(0 if success else 1)
