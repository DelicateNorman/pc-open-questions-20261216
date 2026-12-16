"""Independent finite-support witnesses; only the search uses floating point."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json
from verify import outward

wall = ()

@lru_cache(None)
def moves(config):
    # A configuration lists defects relative to x<=0 up and x>=1 down.
    # Each rung's two sites have labels 2*x and 2*x+1, including negative x.
    changed = set(config)
    bonds = {(0,2),(1,3)}
    for i in config:
        bonds.update(((i-2,i),(i,i+2),(i&~1,i|1)))
    def up(i):
        return (i//2<=0) != (i in changed)
    return tuple((tuple(sorted(changed^{i,j})), 3 if j-i==1 else 1)
                 for i,j in sorted(bonds) if up(i)!=up(j))

def act(vec):
    out = defaultdict(int)
    for state,a in vec.items():
        for target,k in moves(state):
            out[target] += a*k
    return out

def norm2(vec):
    return sum(a*a for a in vec.values())

def gram(states):
    from scipy.sparse import coo_matrix
    targets = {}
    i,j,v = [],[],[]
    for col,state in enumerate(states):
        for target,k in moves(state):
            i.append(targets.setdefault(target,len(targets)))
            j.append(col)
            v.append(float(k))
    K = coo_matrix((v,(i,j)),shape=(len(targets),len(states))).tocsc()
    return (K.T@K).tocsc()

def trial(states,A,rhs,shift):
    from scipy.sparse import eye
    from scipy.sparse.linalg import spsolve
    import numpy as np
    x = spsolve(A+shift*eye(len(states),format='csc'),np.array(rhs,dtype=float))
    scale = 1<<40
    return {p:round(float(a)*scale) for p,a in zip(states,x)},scale

def certify_even(vec,T):
    # The output of act includes all moves leaving the trial support.
    return Q(4*vec[wall]**2,4*norm2(vec)+T*T*norm2(act(vec)))

def certify_odd(vec,scale):
    residual = act(vec)
    residual[wall] -= scale
    return Q(norm2(residual),scale**2)

def run(depth=12):
    from verify import powers
    moments = powers(depth)
    vec = {wall:1}
    for j in range(1,depth+1):
        if j==depth:
            odd = sorted(vec)
        vec = act(vec)
        assert norm2(vec)==moments[j]
    even = sorted(vec)
    print('Independent moment checks through order',2*depth)
    print('supports even / odd:',len(even),len(odd))
    xo,scale = trial(odd,gram(odd),[dict(moves(wall)).get(p,0) for p in odd],0)
    upper = certify_odd(xo,scale)
    print('atom upper, rounded out:',outward(0,upper)[1])
    records = {'scale':scale,'odd':[xo[x] for x in odd]}
    A = gram(even)
    for T in [1,10,100,1000,10**6]:
        xe,_ = trial(even,A,[int(p==wall) for p in even],4/T**2)
        lower = certify_even(xe,T)
        records[str(T)] = [xe[x] for x in even]
        print('T',T,'lower, rounded out:',outward(lower,1)[0])
    if depth==12:
        Path(__file__).with_name('witness.json').write_text(json.dumps(records)+'\n')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    run()
