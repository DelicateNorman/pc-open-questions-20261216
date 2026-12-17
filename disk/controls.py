"""Independent full matrices and direct cubature, without importing verify.py."""
from itertools import product

import numpy as np
import sympy as sp


def direct_spectrum(n):
    """Build matrix of the Schrödinger generator in column-major order."""
    k = n-2
    H = sp.Rational(n,k)**2
    t = max(sp.Rational(1,2), (3*H-3)/(3*H-1))
    # Solve the derivative equation for the weight per Pauli jump.
    w = H*(2*t-1)/(3-2*t)
    generators = [sp.diag(1,1,*([-sp.Rational(2,k)]*k))]
    for vec in ([0,1,1,0], [0,-sp.I,sp.I,0], [1,0,0,-1]):
        a = sp.zeros(n)
        a[:2,:2] = sp.Matrix(2,2,vec)
        generators.append(a)
    I, kron = sp.eye(n), sp.kronecker_product
    M = sp.zeros(n*n)
    for weight, V in zip([1,w,w,w],generators):
        G = V.H*V
        M += weight*(kron(V.conjugate(),V)-(kron(I,G)+kron(G.T,I))/2)
    assert M == M.H
    z = sp.Symbol("z")
    expected = z**(1+k*k)*(z+4*w)**3*(z+(H+3*w)/2)**(4*k)
    assert sp.expand(M.charpoly(z).as_expr()-expected) == 0
    # Diagonal family: derive all eigenvalues including the cross-block modes.
    b = sp.Symbol("b",real=True)
    V = sp.diag(1+sp.I*b,1-sp.I*b,*([-sp.Rational(2,k)]*k))
    G = V.H*V
    M = kron(V.conjugate(),V)-(kron(I,G)+kron(G.T,I))/2
    assert M.is_diagonal()
    modes = [sp.expand(M[j,j]) for j in range(n*n)]
    R0 = max(-x.subs(b,0)/2 for x in modes)
    assert R0 == H/4
    for s in [max(H-2,sp.Rational(1,10**10)), H+2]:
        radii = []
        for x in set(modes)-{sp.S.Zero}:
            val = x.subs(b,sp.sqrt(s))
            radii.append(-sp.simplify(val*sp.conjugate(val))/(2*sp.re(val)))
        assert max(radii) == 1+s
    return n*n


def design(d):
    # Basis mixture plus equal-modulus vectors with ternary phases.
    phases = np.exp(2j*np.pi*np.arange(3)/3)
    flat = np.array([(1,)+v for v in product(phases,repeat=d-1)])/np.sqrt(d)
    return (np.vstack([np.eye(d),flat]),
            np.r_[np.full(d,1/d),np.full(len(flat),d/len(flat))]/(d+1))


def quadrature(n,rng):
    k = n-2
    xs,p = design(2)
    ys,q = design(k)
    x = np.repeat(xs,3*len(q),axis=0)
    y = np.tile(np.vstack([ys*np.exp(2j*np.pi*h/3) for h in range(3)]),(len(p),1))
    weights = np.kron(p,np.tile(q,3)/3)
    assert abs(weights.sum()-1) < 1e-13
    shape = (3,n,n)
    jumps = rng.integers(-3,4,size=shape)+1j*rng.integers(-3,4,size=shape)
    A=B=C=D=F=0.
    sq = lambda z: np.vdot(z,z).real
    for V in jumps:
        V[-1,-1] -= np.trace(V)
        a = V[:2,:2].trace()/2
        A += abs(a)**2
        B += sq(V[:2,:2]-a*np.eye(2))/2
        C += sq(V[2:,:2])/2
        D += sq(V[:2,2:])/k
        F += sq(V[2:,2:]+2*a*np.eye(k)/k)/k
    worst = 0.
    for t in (0.,.23,.5,.84,1.):
        psi = np.column_stack([x*np.sqrt(t),y*np.sqrt(1-t)])
        direct = 0.
        for V in jumps:
            out = psi @ V.T
            overlaps = (psi.conj()*out).sum(axis=1)
            residual = out-psi*overlaps[:,None]
            direct += weights @ (abs(residual)**2).sum(axis=1)
        mean = (n/k)**2*t*(1-t)*A + t*(1-t/3)*B + t*(1-(1-t)/k)*C
        mean += (1-t)*(1-t/2)*D+(1-t)*(1-(1-t)/(k+1))*F
        worst = max(worst,abs(direct-mean))
        assert abs(direct-mean) < 1e-10
    return len(weights)*5,worst


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    rng = np.random.default_rng(20261217)
    print("matrix dimensions", [direct_spectrum(n) for n in range(3,11)])
    tests = [quadrature(n,rng) for n in range(3,11)]
    print(sum(x for x,_ in tests),"weighted inputs; maximum absolute discrepancy",
          max(y for _,y in tests))
