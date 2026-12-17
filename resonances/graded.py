"""Floating evidence for tapering, not certified maxima or optimal fits."""
import numpy as np
from numpy.polynomial.legendre import leggauss


def response(n, freq):
    # Graded v midpoint panels, ordinary Gauss-Legendre sampling of p*k.
    # This experiment normalizes the sampled band mass explicitly. It does
    # not implement the exact weighted moment rule of the proof.
    eta = 1/n
    order = int(np.ceil(2*np.log2(n)))
    xi, beta = leggauss(order)
    cuts = np.linspace(eta, 1-eta, n+1)
    half = np.diff(cuts)/2
    center = cuts[:-1]+half
    v = (center[:, None]+half[:, None]*xi).ravel()
    weight = (half[:, None]*beta).ravel()
    T = 1+3*v**4*(35-84*v+70*v**2-20*v**3)
    prime = 420*(v*(1-v))**3
    P = weight*prime*4/(9*np.pi*T)*np.sqrt((T-1)*(4-T))
    P *= (2/9)/P.sum()
    assert np.min(P)>0 and np.min(prime)>0
    F = 1+(16/9)/(eta-freq**2-1j*eta*freq)
    for j in range(0, len(P), 64):
        subset = slice(j, j+64)
        F += np.sum(P[subset]/(T[subset]-freq[:, None]**2 -
                               1j*eta*freq[:, None]*prime[subset]), axis=1)
    return F


if __name__ == "__main__":
    s = 1+3*np.sin(np.linspace(0, np.pi/2, 401))**2
    ref = (5*s-8+4j*np.sqrt((s-1)*(4-s)))/(9*s)
    for size in (32, 64, 128, 256, 512):
        diff = abs(response(size, np.sqrt(s))-ref)
        print(size, "max / left / right discrepancies times size",
              *(round(float(x)*size, 6) for x in (max(diff), diff[0], diff[-1])))
