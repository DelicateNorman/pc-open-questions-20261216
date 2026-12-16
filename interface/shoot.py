"""Independent floating-point comparison via half-line impedances and spectral quadrature.
This does not produce rigorous enclosures. NumPy 2.5.5, SciPy 1.18.1.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import loggamma,roots_legendre


def compliance(k,side,tol,offset):
    # Inward distance r from a simple zero of F. U=-D*g/g'_out,
    # y=k U, y'=k(D-y^2/(FD)), U(r)~D(0)*r, with D here evaluated at the end.
    endpoint = 1.5 if side==1 else -1.
    def rhs(r,y):
        x = endpoint-side*r
        D = 11/18+x/3
        F = (1+x)*(1.5-x)*(1-x/3)/3
        return k*(D-y*y/(F*D))
    sol = solve_ivp(rhs,(offset,abs(endpoint)),[k*(11/18+endpoint/3)*offset],
                    method='LSODA',rtol=tol,atol=tol*0.1)
    if not sol.success:
        raise ArithmeticError(sol.message)
    return sol.y[0,-1]/k


def integrate(n,tol,offset):
    x,w = roots_legendre(n)
    p = (1+x)/(1-x)
    k = np.hypot(p,1.5)
    # Basu and Jejjala (S43)-(S45), with dnu = pi rho dp/k^2.
    logs = np.log(-np.expm1(-2*np.pi*p))+np.pi*p+4*loggamma(.25+1j*p/2).real
    weights = p*np.exp(logs)/(8*np.pi**2*k**2)*w*2/(1-x)**2
    assert abs(sum(weights)-1)<1e-10
    assert abs(sum(weights/k**2)-2*(1-np.log(2))/3)<1e-10
    u,v = (np.array([compliance(t,s,tol,offset) for t in k]) for s in (1,-1))
    J = np.sum(weights*2*u*v/(u+v))
    print(n,'J',J,'ratio',np.sqrt(2)*(6/5-J),'one-sided means',weights @ u,weights @ v,
          'arithmetic combination',weights @ ((u+v)/2),flush=True)
    return J


if __name__=='__main__':
    first = integrate(36,2e-9,1e-8)
    second = integrate(80,5e-12,1e-10)
    assert abs(first-second)<1e-6
    assert .1683837<second<.1684178
