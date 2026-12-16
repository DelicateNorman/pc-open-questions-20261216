"""Exact moment bounds in the infinite XY ladder domain-wall state."""
from collections import defaultdict
from fractions import Fraction as Q


def powers(k,half=None,rung=3):
    """Even moments of K=2H by integer amplitudes K^j |wall>, 0<=j<=k."""
    L = k if half is None else half
    wall = (1<<(2*L))-1
    along = (1<<(4*L-2))-1
    across = ((1<<(4*L))-1)//3
    out = [1]
    vec = {wall:1}
    for j in range(1,k+1):
        nxt = defaultdict(int)
        for state,a in vec.items():
            for jump,mask,w in ((1,across,rung),(2,along,1)):
                active = (state^(state>>jump))&mask
                while active:
                    bit = active & -active
                    active ^= bit
                    nxt[state ^ bit ^ (bit<<jump)] += w*a
        vec = nxt
        if j%2:
            assert wall not in vec
        else:
            assert vec[wall] == out[j//2]
        out.append(sum(c*c for c in vec.values()))
    return out


def form(mat, v):
    """v^T M^(-1) v by exact Schur complements; verify all pivots."""
    z = [list(map(Q,row))+[Q(x)] for row,x in zip(mat,v)]
    result = Q(0)
    for i,row in enumerate(z):
        pivot = row[i]
        assert pivot>0
        result += row[-1]**2/pivot
        for other in z[i+1:]:
            ratio = other[i]/pivot
            for j in range(i,len(row)):
                other[j] -= row[j]*ratio
    return result


def bounds(m,d,T):
    # Push the spectral measure forward to z = K^2; m[j] = E[z^j].
    s = Q(T*T,4)
    assert s>0 and len(m)>=2*d+3
    def quad(offset):
        A = [[m[i+j+offset]+s*m[i+j+offset+1] for j in range(d+1)]
             for i in range(d+1)]
        return form(A,m[offset:offset+d+1])
    return quad(0), 1-s*quad(1)


def atom_upper(m,d):
    M = [[m[i+j] for j in range(d+1)] for i in range(d+1)]
    return 1/form(M,[1]+[0]*d)


def outward(x,y):
    scale = 10**10
    def fmt(n):
        return f'{n//scale}.{n%scale:010d}'
    return fmt(x*scale//1), fmt(-((-y*scale)//1))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    moments = powers(20)
    print('K even moments through order 10:',moments[:6])
    print('order 40:',moments[-1])
    for T in (1,3,10,100,10**6):
        lo,hi = bounds(moments,9,T)
        assert 0 < lo <= hi <= 1
        print('T =',T,'bounds',*outward(lo,hi))
    print('upper limit for atom by degree 10:',outward(0,atom_upper(moments,10))[1])
