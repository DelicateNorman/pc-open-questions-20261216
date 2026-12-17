"""Heuristic finite search. Only use a bound after exact verification."""
import json
import numpy as np
from scipy.optimize import minimize
from scipy.signal import find_peaks


def table(n):
    # Pin one low resonance. Interpolate the band part of the spectral density.
    a = np.full(n, 2/9/(n-1))
    a[0] = 16/9
    t = np.linspace(0, np.pi, 2*n-1)[1::2]
    r = np.r_[1e-6, 2.5-1.5*np.cos(t)]
    m = np.sin(t)**2/r[1:]
    a[1:] = (2/9)*m/m.sum()
    w = np.r_[1e-6, np.maximum(np.sin(t)*1.8/((n-1)*np.sqrt(r[1:])), 1e-3)]
    init = np.r_[a, r, w, 0.98]
    fine = np.linspace(1, 4, 12001)
    s = np.linspace(1., 4., 130)

    def margin(z, x, jac=False):
        a, r, w = np.split(z[:-1], 3)
        v = np.sqrt(x[:, None])
        B = 1/(r - x[:, None] - 1j*w*v)
        response = 1 + B @ a
        if jac:
            Q = B*B*a
            J = np.column_stack((B, -Q, 1j*v*Q))
            return np.column_stack((-2*(J*response.conj()[:, None]).real,
                                     np.full(len(x), 2*z[-1])))
        return z[-1]**2-abs(response)**2

    for iteration in range(14):
        opt = minimize(lambda z: z[-1], init, jac=lambda z: np.eye(len(z))[-1],
                       method='SLSQP', constraints=[
                           dict(type='eq', fun=lambda z: z[:n].sum()-2,
                                jac=lambda z: (np.arange(len(z)) < n).astype(float)),
                           dict(type='ineq', fun=lambda z: margin(z, s),
                                jac=lambda z: margin(z, s, True))],
                       bounds=[(0.00002, 2)]*n + [(1e-6, 1e-6)] + [(1.00001, 3.99999)]*(n-1) +
                              [(1e-6, 1e-6)] + [(0.008, 2)]*(n-1) + [(1/3, 2)],
                       options=dict(ftol=5e-11, maxiter=200))
        init = opt.x
        gap = -margin(init, fine)
        if max(gap) < 2e-8:
            break
        s = np.unique(np.r_[s, fine[find_peaks(gap)[0]]])
    scale = 10**7
    modes = np.rint(init[:-1].reshape(3, n)*scale).astype(int).T
    modes[0, 0] += 2*scale - modes[:, 0].sum()
    error = np.sqrt(np.max(1-margin(np.r_[modes.T.ravel()/scale, 1], fine)))
    return dict(scale=scale, bound=int(np.ceil(error*10000+0.25))*1000, modes=modes.tolist())


if __name__ == "__main__":
    print(json.dumps([table(n) for n in [2, 4, 8, 16]], indent=1))
