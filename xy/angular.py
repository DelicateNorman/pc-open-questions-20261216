"""Two independent computations of the reflected harmonic; diagnostics only."""
import numpy as np
from math import factorial
from numpy.polynomial.legendre import leggauss

# The disk argument allows any base law of the two spins.
roots = np.exp(2j*np.pi*np.arange(7)/7)
s, t = (x.ravel() for x in np.meshgrid(roots, roots))
logbase = (1.2*s*t.conj()*np.exp(-.64j)+(.8+.3j)*s-.5*t).real
obs = s.conj()*t
powers = np.array([(s/2)**i*(t.conj()/2)**j/(factorial(i)*factorial(j))
                   for i in range(3) for j in range(3)])


def weights(z,w):
    return np.exp(logbase+(z[:,None].conj()*s+w[:,None].conj()*t).real)


def circle(r):
    u = np.exp(2j*np.pi*np.arange(48)/48)
    z, w = (x.ravel() for x in np.meshgrid(u,u))
    a = weights(r*z,r*w)
    h = (z*w.conj())**2
    f = (a @ obs)/a.sum(axis=1)
    answer = (h*f).mean()
    wrong = (h*(a @ obs)).mean()/a.sum(axis=1).mean()
    return answer,wrong

def mixed(z,w):
    # Divide the two Taylor series in bar(z), w after tilting.
    a = weights(z,w)
    den = (powers @ a.T).reshape(3,3,-1)
    num = ((powers*obs) @ a.T).reshape(3,3,-1)
    coef = np.empty_like(num)
    for i in range(3):
        for j in range(3):
            other = sum(den[k,l]*coef[i-k,j-l] for k in range(i+1)
                        for l in range(j+1) if k+l)
            coef[i,j] = (num[i,j]-other)/den[0,0]
    return 4*coef[2,2]


def disk(r):
    x, g = leggauss(8)
    x, g = (x+1)/2, g/2
    phase = np.exp(2j*np.pi*np.arange(24)/24)
    grid = (r*np.sqrt(x[:,None])*phase).ravel()
    mass = np.repeat(g*(1-x)*r*r/24,24)
    assert abs(mass.sum()-r*r/2)<1.e-14
    iz, iw = (a.ravel() for a in np.indices((len(grid),)*2))
    z, w = grid[iz], grid[iw]
    d = np.concatenate([mixed(z[i:i+768],w[i:i+768]) for i in range(0,len(z),768)])
    assert np.max(abs(d)) < 28/16
    return (mass[iz]*mass[iw]*d).sum()


def gauge():
    rng = np.random.default_rng(4145)
    theta, psi, A = rng.uniform(-np.pi,np.pi,size=(3,257))
    alpha = theta-psi
    b = A-psi+np.roll(psi,-1)
    assert np.max(abs(np.cos(theta-np.roll(theta,-1)-A)
                      -np.cos(alpha-np.roll(alpha,-1)-b)))<4.e-15
    r = np.exp(-1j*psi)
    spin = np.exp(1j*alpha)
    trans = (1j*r)*((1j*r).conj()*spin).real
    assert np.max(abs(trans-1j*np.sin(theta)*r))<2.e-15
    assert np.max(abs(spin-2*trans-r**2*spin.conj()))<2.e-15
    assert abs(trans.mean()-1j*spin.mean().imag)>1.e-4
    print("257 sites; gauge and projection passed, wrong projection rejected")


if __name__ == "__main__":
    gauge()
    for r in (.1,.4,1.0):
        value, bad = circle(r)
        other = disk(r)
        print(r, "circle", value, "disk",other,"error",abs(value-other),
              "wrong normalization error", abs(value-bad))
        assert abs(value-other)<1.e-12 and abs(value)<7*r**4/16
        assert abs(value-bad)>1.e-8
