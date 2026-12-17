"""Diagnostics: matrix conjugation and a near-optimal first step. Not a proof."""
from math import sin, cos, sqrt
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre

pauli = np.array([[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
nodes, weights = roots_legendre(32)


def eta(r):
    return np.hypot(sin(r), cos(r)-np.sinc(r/np.pi))


def step(f, h):
    r = np.linalg.norm(f)
    if r == 0:
        return np.zeros(3)
    n = f/r
    p = h-n*np.dot(n,h)
    A = sin(r)**2/r-sin(2*r)
    B = cos(2*r)-np.sinc(2*r/np.pi)
    return A*np.cross(n,h)+B*p


def matrix(f,h):
    H = np.einsum("i,ijk->jk",h,pauli)
    X = 1j*np.einsum("i,ijk->jk",f,pauli)
    def rotate(t):
        u = expm(t*X)
        return u @ H @ u.conj().T
    r = rotate(1) - sum(w*rotate((s+1)/2)/2 for s,w in zip(nodes,weights))
    return np.einsum("ijk,kj->i",pauli,r)/2


def test():
    rng = np.random.default_rng(29343)
    error = 0.
    for r in (0.,1.e-6,.04,.1,.4,1.,1.98,np.pi,6.22):
        for i in range(8):
            n = rng.normal(size=3)
            n /= np.linalg.norm(n)
            h = (n if i == 0 else rng.normal(size=3))
            f = r*n
            k = step(f,h)
            direct = matrix(f,h)
            error = max(error,np.linalg.norm(k-direct))
            if 0.01 <= r <= .4 and i:
                p = h-n*np.dot(n,h)
                assert np.dot(p,direct.real) < -1.24*r*r*np.dot(p,p)
    assert error < 5.e-13
    assert np.linalg.norm(matrix([.3,0,0],[0,1,0])-step(np.array([-.3,0,0]),[0,1,0])) > .4
    print("72 matrix cases; max discrepancy",error,"; reversed axis rejected")

def spiral():
    # The planar one-step optimizer from [1] for final radius x.
    x = 1.987119331163
    m = eta(x)
    df = 2*((x*sin(x))**2-(sin(x)-x*cos(x))**2)/x**3
    def rhs(t,y):
        r = x*t*(2-t)
        w = eta(r)/m
        radial = sqrt(max(0.,(1-w)*(1+w)))
        rate = 2*x*(1-t)/radial if t < .99999 else 2*sqrt(x)*m/sqrt(df)
        n = np.array([cos(y[0]),sin(y[0]),0.])
        p = np.array([-n[1],n[0],0.])
        k = step(r*n,radial*n+w*p)
        return rate*np.r_[w/r if r else 1/m, k, 1., np.linalg.norm(k),
                          np.linalg.norm(step(y[1:4],k))]
    sol = solve_ivp(rhs,(0.,1.),np.zeros(7),rtol=2.e-10,atol=2.e-12,
                    method="DOP853",max_step=1/80)
    assert sol.success
    sizes = sol.y[4:,-1]
    print("spiral K1 K2 K3:",*map(float,sizes))
    assert max(abs(sizes[:2]-6.21059349558)) < 2.e-6
    assert 0 < sizes[2] < 6.21


if __name__ == "__main__":
    test()
    spiral()
