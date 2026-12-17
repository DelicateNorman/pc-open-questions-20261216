"""Auxiliary numerical stress tests; these are not the proof."""
import numpy as np
from numpy.linalg import eigh, norm, qr

rng = np.random.default_rng(79)


def sample(d, ranks):
    # Generate in the physical order, then reorder along the chords.
    frames = []
    for k, r in enumerate(ranks):
        x = rng.normal(size=(d, r))+1j*rng.normal(size=(d, r))
        if k:
            z = frames[-1] if k<4 else np.column_stack([frames[0], frames[-1]])
            q = qr(z)[0]
            for _ in range(2):
                x -= q@(q.conj().T@x)
        frames.append(qr(x)[0])
    return [frames[i]@frames[i].conj().T for i in [0,2,4,1,3]]


def dot(x, y):
    return np.vdot(x, y).real


def check(p):
    eye = np.eye(len(p[0]))
    S = sum(p)
    eig, U = eigh(S)
    k = eig[-1]
    psi = U[:, -1]
    P = lambda i:p[i%5]
    a = lambda i:norm(P(i)@psi)
    c = lambda i:norm(P(i)@P(i+1)-P(i+1)@P(i),ord=2)
    M = max(c(i)*c(i+2) for i in range(5))
    D = S-2*eye
    v = lambda i,s:P(i)@P(i+s)@psi
    r = lambda i,s:(eye-P(i-1)-P(i+1))@v(i,s)
    tol = 2e-11
    for i in range(5):
        assert norm(P(i)@P(i+2)) < tol
        assert norm(r(i,1)) <= c(i)*a(i+1)+tol
        assert norm(r(i,-1)) <= c(i-1)*a(i-1)+tol
    z = sum(v(i,s) for i in range(5) for s in [-1,1])
    assert norm(z-k*(k-1)*psi) < tol
    # Index the cycle by the edge of the directed term, not its starting vertex.
    residuals = [r(i,1) if i%2==0 else r(i+1,-1) for i in range(10)]
    t = np.array(list(map(norm,residuals)))
    cop = t@(t-2*np.roll(t,1)+2*np.roll(t,2))
    assert cop > -tol
    bad = -sum(dot(x,x)+2*dot(x,residuals[(j+1)%10])
               for j,x in enumerate(residuals))
    direct = -sum(norm(r(i,1)+r(i,-1))**2+2*dot(r(i,1),r(i+2,-1))
                  for i in range(5))
    assert abs(bad-direct) < tol
    good = 0.
    for i in range(5):
        for s in [1,-1]:
            for u in [1,-1]:
                h = dot(v(i,s),D@v(i+2,u))
                if (s,u)==(1,-1):
                    h += dot(r(i,1),r(i+2,-1))
                assert abs(h)<=M*a(i+s)*a(i+2+u)+tol
                good += 2*h
    assert bad<=4*M*k+tol and good<=8*M*k+tol
    assert abs(dot(z,D@z)-good-bad) < tol
    assert (k-2)*k*(k-1)**2 <= 12*M+tol
    return k>2+tol


if __name__ == "__main__":
    profiles = [(4,[1]*5), (6,[2]*5), (9,[3]*5),
                (12,[3,4,2,4,3]), (14,[4]*5)]
    print("positive excess cases by profile", [sum(check(sample(d,r)) for _ in range(40))
                                                for d,r in profiles])
    # Include zero ranks and repeated projections with zero denominator.
    zero = np.zeros((3,3))
    assert not check([np.eye(3),np.eye(3),zero,zero,zero])
    assert not check([zero]*5)
    print("200 complex tests and two zero-denominator cases passed")
