"""Independent floating-point check of the radial spectral integral. Not a certificate."""
from itertools import permutations
from functools import lru_cache
from math import pi
from flint import arb, acb, ctx
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre


@lru_cache(maxsize=4)
def table(mu,panels):
    # Euler-transformed 2F1 has c-a-b=1. Resolve the endpoint with z=1-u^8.
    with ctx.workprec(184):
        m = acb(0,mu)
        a,b,c = m/2+0.25,m/2-0.25,1+m
        amp = 2*(m+1.5).gamma()/(arb.pi().sqrt()*c.gamma())
        def sample(i):
            z = acb(1-(arb(i)/panels)**8)
            f = amp*z.hypgeom_2f1(a,b,c)
            if not f.is_finite() or f.rad()>arb('1e-20'):
                raise ArithmeticError("table precision")
            return complex(f)
        return CubicSpline(np.linspace(0,1,panels+1),[sample(i) for i in range(panels+1)])


def grid(n):
    # Same positive half-line rule for the minimum and both successive gaps.
    x,w = roots_legendre(n)
    t,v = (1+x)/2,w/2
    p,wt = [],[]
    for left,right in [(0,.2),(.2,.5),(.5,1.)]:
        u = left+(right-left)*t
        p.append(u**5/4)
        wt.append(5*v*(right-left)*u**4/4)
    for left,right in zip([.25,.75,2,6,18],[.75,2,6,18,54]):
        p.append(left+(right-left)*t)
        wt.append((right-left)*v)
    p.append(54/t**2)
    wt.append(108*v/t**3)
    return np.concatenate(p),np.concatenate(wt)


def vertex(k,p,q,mu,spline):
    plus = k*k+(p+q)**2
    minus = k*k+(p-q)**2
    R = (plus+minus)/2
    y = plus*minus/R**2
    factor = spline(np.sqrt(np.sqrt(np.sqrt(y))))
    value = factor*k*np.sqrt(R)/(plus*minus)*np.exp(1j*mu*np.log(p*q/R))
    return value,plus


def integral(k,mu,n,panels):
    s = table(mu,panels)
    x,w = grid(n)
    total = 0.
    for a in range(0,len(x),12):
        p = x[a:a+12,None,None]
        q = p+x[None,:,None]
        r = q+x[None,None,:]
        weights = w[a:a+12,None,None]*w[None,:,None]*w[None,None,:]
        subtotal = 0.
        for k1,k2,k3 in set(permutations(k)):
            v1,d1 = vertex(k1,q,r,mu,s)
            v2,d2 = vertex(k2,p,r,mu,s)
            v3,d3 = vertex(k3,p,q,mu,s)
            root = np.sqrt(d1*d2*d3)
            u = ((p+q)*(q+r)*(p+r)+p*k1**2+q*k2**2+r*k3**2)/root
            # arccos(u)/sqrt(1-u^2), analytic at u=1. Use half angles.
            z = np.sqrt(abs(1-u)/2)
            angle = np.where(u<1,np.arcsin(np.minimum(1,z)),np.arcsinh(z))
            ratio = np.divide(angle,z,out=np.ones_like(z),where=z>0)/np.sqrt((1+u)/2)
            subtotal += np.sum(weights*(p*q*r/root)*ratio*(v1*v2*v3).real)
        total += subtotal
    return 4*pi*total*(6//len(set(permutations(k))))


if __name__=='__main__':
    for mu in (0.5,1.,2.):
        for n,panels in [(8,512),(12,1024),(18,2048)]:
            for k in [(1.,1.,1.),(1.,1.2,.9)]:
                print('spectral',mu,n,panels,k,integral(k,mu,n,panels),flush=True)
