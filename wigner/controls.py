"""Independent continuous quadrature and finite phase diagnostics, not proof."""
from itertools import combinations
from math import exp, pi, sqrt
import numpy as np
from scipy.integrate import quad


def integral(f):
    v, err = quad(f, -np.inf, np.inf, epsabs=2.e-12, epsrel=2.e-12)
    assert err < 1.e-10
    return v


def close(x, y):
    assert abs(x-y) < 1.e-10, (x, y)


# Blocks A_ij = a_ij (0.7 vacuum + 0.3 thermal of mean 1).
labels = np.arange(-2, 3)
a = np.diag([1., 4., 7., 4., 1.])
for i, j, c in [(0,2,.75), (2,4,-.5), (0,4,.125), (1,3,-1.25)]:
    a[i,j] = a[j,i] = c
a /= 17
w = a.diagonal()
assert np.linalg.eigvalsh(a).min() > 0
pairs = list(combinations(range(5), 2))
edges = [(i,j) for i,j in pairs if a[i,j] != 0]
for k in range(5):
    assert w[k] >= 2*sum(abs(a[i,j]) for i,j in edges if i+j == 2*k)
# All frequency differences in either coordinate have magnitude below 19.
u, v = np.indices((19,19)).reshape(2,-1)*(2*pi/19)
waves = np.exp(1j*np.outer(u,labels)+1j*np.outer(v,labels**2))
phase = (waves[:,:,None] * waves[:,None,:].conj()).real
delta = labels[:,None]-labels[None,:]


def variance(s, thermal_only=False):
    z = (s*delta)**2/4
    kernel = .3*np.exp(-3*z)
    if not thermal_only:
        kernel += .7*np.exp(-z)
    trace = np.einsum("kij,ij->k",phase,a*kernel)
    close(trace.mean(), .3 if thermal_only else 1.)
    return trace.var()


def nu(p):
    return (.7*exp(-p*p)+.3*exp(-p*p/3)/sqrt(3))/sqrt(pi)


squared = integral(lambda p: nu(p)**2)
vline = integral(variance)
expected = 4*pi*squared*sum(a[i,j]**2/(j-i) for i,j in edges)
close(vline, expected)
assert abs(vline-expected/2) > 1.e-3
print("variance on line, phase quadrature and marginal:", vline, expected)
# Integrate translated Wigner overlaps using the two Gaussian widths.
widths = [(1,.7),(3,.3)]


def overlap(d):
    return sum(r*t*exp(-d*d/(b+c))/(pi*(b+c)) for b,r in widths for c,t in widths)


cline = integral(lambda s: 2*pi*sum(w[i]*w[j]*overlap((j-i)*s) for i,j in pairs))
close(cline,2*pi*squared*sum(w[i]*w[j]/(j-i) for i,j in pairs))
assert vline < cline
print("overlap on line:", cline)

# T selects the vacuum branch in the direct-sum Gram factorization.
plane = integral(lambda s: pi*abs(s)*variance(s, True))
target = 2*pi*sum(2*(.3*a[i,j])**2/(3*(j-i)**2) for i,j in edges)
close(plane, target)
assert abs(plane-target/(2*pi)) > 1.e-4
print("residual plane integral, radial and HS:",plane,target)
# Without the quadratic phase, pairs with a common difference can interfere.
phase = np.cos(u[:,None,None]*delta)
wrong = integral(variance)
assert abs(vline-wrong) > 1.e-3
print("linear-only phases fail:",wrong)
