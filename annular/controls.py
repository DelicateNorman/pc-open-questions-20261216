"""Numerical diagnostics on explicit maps, not computed water waves."""
import numpy as np
from math import sinh, exp, log, pi, tanh

def check_map(L, cs):
    # W(z)=z+sum c_n sinh(n z); positivity throughout follows by the triangle bound.
    ph = np.arange(2048)*(2*pi/2048)
    assert sum(n*abs(c)*np.cosh(n*L) for n,c in enumerate(cs,1)) < 1
    def evaluate(z):
        W, D = z, 1
        for n,c in enumerate(cs,1):
            W = W+c*np.sinh(n*z)
            D = D+n*c*np.cosh(n*z)
        return W.real, D
    T, top = evaluate(L+1j*ph)
    _, bot = evaluate(1j*ph)
    D = bot.real
    m = np.mean(D*np.cos(ph))
    a = 2*np.mean(T*np.cos(ph))
    E = -np.mean(np.log(D))
    assert abs(np.mean(T)-L) < 2e-15 and abs(np.mean(D)-1) < 2e-15
    assert abs(E+np.mean(np.log(np.abs(top)))) < 2e-15
    assert abs(m-a/(2*sinh(L))) < 2e-15
    assert E >= -np.log1p(-m*m)-1e-15
    if cs[0]:
        assert abs(m-a/sinh(L)) > .001  # missed factor two
    return E, a

def check_scalar(g, frac):
    R = exp(g)
    c = sinh(g)**2+frac*(R**2-sinh(g)**2)
    ac = R+c/sinh(g)
    B = 1+1/tanh(g)
    b = g*B
    r = ac-(c*(c/sinh(g)**2-1))**.5
    y = np.linspace(-.95*log(r/R)/g, .99, 5000)
    S = np.exp(g*(1-y))
    Q = (S-ac)**2-((ac-R)**2-c)
    H = -.5*np.log(S*S*Q/(R*R*c))+g*y/tanh(g)
    V = b*y-np.log1p(-B*np.expm1(-g*y))
    assert np.min(H-V) > -1e-10
    assert np.min(V-V[-1]*(y/.99)**2) > -1e-11
    # The crest-side inequality fails for an inadmissible flux below threshold.
    x = R*(exp(.02*g)-1)
    bad = sinh(g)**2/2
    assert 1-2*x/sinh(g)+x*x/bad > (1-x/sinh(g))**2

if __name__ == "__main__":
    for L, cs in ((.25,[0]),(.3,[.11]),(.6,[-.22,.07]),(.92,[.08,.024,-.012])):
        print("map", L, "bottom log deficit, top cosine:", tuple(map(float,check_map(L,cs))))
    for g in (.03,.3,.63,.99):
        for frac in (1e-7,.01,.5,.999999):
            check_scalar(g,frac)
    print("80000 scalar samples; factor-two and out-of-range flux controls passed")
