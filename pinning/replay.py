"""Verify the published witnesses without NumPy/SciPy or solving a linear system."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json, sys

L = 13  # rungs -12 through 13, including one rung each side for leakage
offset = 2*(L-1)
wall = (1<<(2*L))-1
times = {1:'0.94862666',10:'0.93975947',100:'0.90601628',
         1000:'0.79455209',10**6:'0.00014669'}

def require(valid, msg):
    if not valid:
        raise ValueError(msg)

def bonds(a,b):
    return [(1<<i | 1<<(i+1),3) for i in range(a,b,2)] + [
        (1<<i | 1<<(i+2),1) for i in range(a,b-2)]

full = bonds(0,4*L)

def apply(vec,edges=full):
    y = defaultdict(int)
    for x,c in vec.items():
        for mask,mult in edges:
            if (x & mask) not in (0,mask):
                y[x^mask] += c*mult
    return y

def n2(vec):
    return sum(v*v for v in vec.values())

def labels(x):
    return tuple(i-offset for i in range(4*L) if (x^wall)>>i & 1)

def vector(weights,states):
    require(type(weights) is list and len(weights)==len(states)
            and all(type(a) is int for a in weights), 'bad integer coefficients')
    return dict(zip(states,weights))

def check(cert):
    require(type(cert) is dict and set(cert)=={'scale','odd',*map(str,times)},'bad fields')
    s = cert['scale']
    require(type(s) is int and s>0,'scale must be a positive integer')
    v = {wall:1}
    for _ in range(11):
        v = apply(v)
    odd = sorted(v,key=labels)
    even = sorted(apply(v),key=labels)
    require((len(odd),len(even))==(2222,3620),'unexpected support')
    # No defect on either outer rung, so no active edge is missing.
    require(all((x&3)==3 and (x>>(4*L-2))==0 for x in odd+even),'boundary leakage')
    y = apply(vector(cert['odd'],odd))
    y[wall] -= s
    upper = Q(n2(y),s*s)
    require(upper < Q('0.94063787'),'failed atom upper bound')
    for T,target in times.items():
        a = vector(cert[str(T)],even)
        require(a[wall]!=0,'no overlap')
        bound = Q(4*a[wall]**2, 4*n2(a)+T**2*n2(apply(a)))
        require(bound > Q(target),'failed finite-time lower bound')
    return upper

def controls(cert):
    small = bonds(offset,offset+4)
    v = apply(apply({wall:-1},small),small)
    v[wall] += 40
    inside,actual = n2(apply(v,small)),n2(apply(v))
    require(inside==0 and actual>0,'missed external hops')
    print('four-site trial: projected vs true squared residual',inside,actual)
    for key,wrong in [('odd',[0]*2222),('1',[0]*3620),('scale',0),
                      ('10',[1]*3619),('1000',[0.5]*3620)]:
        try:
            check({**cert,key:wrong})
        except ValueError:
            continue
        raise RuntimeError('accepted a bad witness')
    print('rejected five invalid or insufficient certificates')

if __name__=='__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('witness.json')
    cert = json.loads(path.read_text())
    print('certified atom upper bound:',check(cert))
    print('certified strict lower bounds by T:',times)
    controls(cert)
