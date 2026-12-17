"""Independent spin matrix vs filled-mode calculation. Numerical diagnostics."""
from itertools import combinations
import numpy as np
from scipy.linalg import eigh


def matrix(r, vacancy=0., pair_mode='same'):
    A = np.zeros((2**r,2**r))
    for x in range(len(A)):
        for i in range(r):
            A[x,x^(1<<i)] += vacancy
        for i in range(r-1):
            v = (x>>i)&3
            if pair_mode=='all' or (v in (0,3))==(pair_mode=='same'):
                A[x,x^(3<<i)] += 1.
    return A


def top(A):
    val, vec = eigh(A,subset_by_index=[len(A)-1]*2)
    return val[-1],vec[:,-1]


def check(r):
    z = np.arange(1,r+1)
    filled = z[:r//2]
    sine = np.sqrt(2/(r+1))*np.sin(np.pi*np.outer(z,filled)/(r+1))
    K = sine @ sine.T
    exact = (2*np.cos(np.pi*filled/(r+1))).sum()
    A = matrix(r)
    val,u = top(A)
    flip = sum(1<<i for i in range(1,r,2))
    staggered = u[np.arange(len(A))^flip]**2
    expected = np.zeros_like(staggered)
    for S in combinations(range(r),r//2):
        expected[sum(1<<i for i in S)] = np.linalg.det(K[np.ix_(S,S)])
    if not abs(val-exact)<1e-11 or not np.abs(staggered-expected).sum()<1e-10:
        raise ArithmeticError("energy or row pattern")
    if r>=4 and np.abs(u**2-expected).sum()<0.1:
        raise ArithmeticError("failed to reject missing stagger")

    if r<=8:
        # At width two the incorrect matrix has the same maximum, twice.
        # Direct transfer counting gives exactly half the inputs per bond.
        target = (r-1)*2**(r-1)
        wrong = matrix(r,pair_mode='all')
        if np.sum(A*A)!=target or np.sum(wrong*wrong)==target:
            raise ArithmeticError("pair degree check")
        if r==2:
            print("R=2 control: same top eigenvalue, squared traces",target,
                  int(np.sum(wrong*wrong)))
        elif abs(top(wrong)[0]-exact)<0.1:
            raise ArithmeticError("failed to reject unconstrained paired flips")
    eq = top(matrix(r,vacancy=1))[0]
    if not (r+(r-1)/2-1e-11 <= eq <= r+exact+1e-11):
        raise ArithmeticError("equal-cost chain")
    print(r, "energy error %.3g, distribution L1 %.3g, equality L_R/(2R) %.9f"
          % (abs(val-exact), np.abs(staggered-expected).sum(), eq/(2*r)))


if __name__=="__main__":
    for r in [2,4,6,8,10]:
        check(r)
    print("rejected missing stagger R=4..10 even and unconstrained pair R=2..8 even")
    for r in (64,1024,16384):
        k = np.arange(1,r//2+1)
        p = np.pi*k/(r+1)
        i = r//2
        cross = 2/(r+1)*np.sum(np.sin(i*p)*np.sin((i+1)*p))
        print(r,"energy/(2R) %.10f, central equal physical parity %.10f"
              % (np.cos(p).sum()/r, .5+2*cross**2))
    print("limits %.10f %.10f" % (1/np.pi,.5+2/np.pi**2))
