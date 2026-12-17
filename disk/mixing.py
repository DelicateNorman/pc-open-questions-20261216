"""Stress tests for the mixing inequality; Y need only have the singular pair."""
from fractions import Fraction as Q

import numpy as np


def one(n, rng, t):
    k = n-2
    H = (n/k)**2
    rand = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
    V = rand(3,n,n)
    for v in V:
        # Vary the size and direction of leakage; include near-block cases.
        v[2:,:2] *= 10**rng.uniform(-6,.5)
        v[:2,2:] *= 10**rng.uniform(-6,.5)
        v[2:,2:] -= np.eye(k)*np.trace(v)/k
    assert np.linalg.norm(V[0]@V[0].conj().T-V[0].conj().T@V[0]) > 1e-10
    Y = np.zeros((n,n),complex)
    Y[0,1] = 1
    Y[1:,[0]+list(range(2,n))] = np.linalg.qr(rand(n-1,n-1))[0]
    G = sum(v.conj().T@v for v in V)
    g = np.trace(G[:2,:2]).real/2
    val = sum(v.conj().T@Y@v for v in V)[0,1]-g
    assert val.real < 0
    r = abs(val)**2/(-2*val.real)
    a = V[:,:2,:2].trace(axis1=1,axis2=2)/2
    A = np.vdot(a,a).real
    C = np.linalg.norm(V[:,2:,:2])**2/2
    B = g-A-C
    b,c = V[:,0,1],V[:,1,0]
    z = np.vdot(c,b)
    phase = 1j*np.exp(-.5j*np.angle(z))
    delta = (np.vdot(b,b).real+np.vdot(c,c).real)/2-abs(z)
    assert delta <= 2*(g-r)+2*np.sqrt(B*C)+1e-10
    X = np.array([[1,phase],[1,-phase]])/np.sqrt(2)
    terms = np.array([[x.conj()@v[:2,:2]@x for v in V] for x in X])
    assert abs(np.linalg.norm(terms-a)**2-delta) < 1e-10
    # Average over complement basis vectors, not Haar. Only nonnegative
    # complement variance is discarded in the lower bound.
    states = []
    for x in X:
        for y in np.eye(k):
            for unit in (1,-1,1j,-1j):
                states.append(np.r_[x*np.sqrt(t),y*unit*np.sqrt(1-t)])
    W = np.array(states).T
    escape = sum(np.linalg.norm(v@W-W*(W.conj()*(v@W)).sum(axis=0))**2
                 for v in V)/len(states)
    rest = H*t*(1-t)*A + t*(1-(1-t)/k)*C
    assert escape+1e-10 >= rest+t*B-t*t*delta/2
    mix = .1*escape+.9*(rest+t*(1-t/3)*B)
    assert mix+1e-10 >= H*t*(1-t)*r


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    rng = np.random.default_rng(261123556)
    for n in range(3,9):
        k = n-2
        H = Q(n,k)**2
        t = (H-1)/(H-Q(19,60))
        beta = H*t*(1-t)
        assert beta == t*(1-Q(9,10)*t/3-Q(1,10)*t/6)
        margin = t*(1-(1-t)/k-Q(3,20)*t)-beta
        assert margin/t**2 == Q(1,6)-Q(41*k,240*(k+1)) > 0
        assert Q(1,2) < t < (H-1)/(H-Q(1,3)) and beta > t*t/10
        for _ in range(100):
            one(n,rng,float(t))
        print(n,"upper",1/beta,"margin / t^2",margin/t**2)
    print("600 nonnormal trials passed; scalar contraction tests, not eigenmode claims")
