"""Independent quadratures supporting the gap calculation (not certificates)."""
from mpmath import mp as m


def trial(terms, prec):
    m.dps = prec
    coeff = [(m.mpf(a), m.mpf(t), m.mpf(g)) for a, t, g in terms]
    d = m.mpf(1)/3
    def F(s):
        return 1 + sum(a/(t-s-1j*g*m.sqrt(s)) for a, t, g in coeff)

    def inside(u):
        s = (5-3*m.cos(u))/2
        # Upper root of f + 1/(9 f) = (10 s - 16)/(9s).
        f = d*m.exp(1j*m.acos((5*s-8)/(3*s)))
        return abs(F(s))**2 - d*d + 1j*abs(F(s)-f)**2

    def outside(u):
        # s=1-u^2 and s=4+v^2. Rationalize H on the left.
        s = 1-u*u
        h = m.sqrt(3+u*u)
        left = 18*s/(h*(8-5*s+4*u*h))*m.im(F(s))
        return left

    def tail(v):
        s = 4+v*v
        h = m.sqrt(3+v*v)
        return 2*(5*s-8-4*v*h)/(s*h)*m.im(F(s))

    result = m.quad(inside,[0, m.pi/3, 2*m.pi/3, m.pi])/m.pi
    # Resolve the third example's pole neighborhood at u=sqrt(1-.04).
    cut = [0, .5, .9, .97, .977, .98, .983, .99, 1]
    leak = (m.quad(outside, cut)+m.quad(tail,[0, 1, 3, m.inf]))*2*d*d/m.pi
    assert result.real > 0 and result.imag > 0 and leak > 0
    return result, leak, abs(result.real-result.imag-leak)


if __name__ == "__main__":
    for mode in [[(2, 1, 2)], [(1, 2, 5), (1, 3, 1)],
                 [('1.7', '.04', '.03'), ('.2', '1.5', '.35'), ('.1', 3, '.25')]]:
        low, high = [trial(mode, p) for p in (32, 58)]
        assert max(abs(low[i]-high[i]) for i in range(2)) < 1e-24
        assert high[2] < 1e-44
        print(len(mode), "modes: weighted gap", m.nstr(high[0].real, 9),
              "leakage", m.nstr(high[1], 9), "residual", m.nstr(high[2], 4))
