"""All-pair schedule diagnostic. Does not optimize the block transfers."""
from mpmath import mp as m

m.dps = 63


def pair(L, n, i, probe):
    v = 2*L/(m.pi*n)
    delta = m.mpf(2)**i
    r = delta/(2*v)
    q = m.sqrt(abs(1-r*r))
    a = (m.acos(r) if r < 1 else m.acosh(r))/(v*q) if q else 1/v
    energy = 2*delta + v*v*a
    loss = m.mpf("1.5")*delta*a
    if probe:
        def k(t):
            return delta*m.sin(t)*m.cos(t)
        cuts = [0, m.pi/4, m.pi/2]
        for exact, integrand in [
                (a, lambda t: 1/(v+k(t))),
                (energy, lambda t: (v+2*k(t))**2/(v+k(t))),
                (loss, lambda t: delta*(1+m.sin(t)**2)/(v+k(t)))]:
            assert abs(m.quad(integrand, cuts)/exact-1) < m.mpf("1e-47")
    return a, energy, loss


for n in (8, 16, 32, 64, 128):
    L = 2**n
    A, E, I = [sum(z) for z in zip(*(pair(L, n, i, i in (0, n//2, n-1))
                                     for i in range(n)))]
    assert A < 3*L and E < 3*L
    defect = (A*L-I)/n**2
    assert 0 < defect < m.pi**2/4
    print("n", n, "cost/L", m.nstr(E/L, 10),
          "(LT-I)/n^2", m.nstr(defect, 10))
