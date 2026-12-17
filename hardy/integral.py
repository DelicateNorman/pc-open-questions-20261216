"""Fourth-order overlap: position-space and frequency-space diagnostics."""
from math import pi
import numpy as np
from numpy.polynomial.legendre import leggauss


def nodes(n,b):
    x,w=leggauss(n)
    return (x+1)*b/2,w*b/2


def frequency(n):
    x,w=nodes(n,0.5)
    x=np.r_[-x,x]
    w=np.r_[w,w]*(1-2*abs(x))**2/(2*pi)
    p=x[:,None,None]
    r2=x[None,:,None]**2+x[None,None,:]**2
    diff=np.sqrt((p+2)**2+r2)-np.sqrt((p+1)**2+r2)
    return pi*pi*np.einsum('i,j,k,ijk',w,w,w,diff)


def auto(z):
    # Autocorrelation of the 1D squared sinc envelope.
    x=z/2
    y=x*x
    return np.where(abs(x)<0.02,(1/6-y/120+y*y/5040-y**3/362880)/pi,
                    (1-np.sinc(x/pi))/(pi*y))


def spatial(n,R):
    # Split the positive octant by its largest coordinate r.
    # In each sector other coordinates are r*u and r*v; Jacobian r^2.
    u,w=nodes(n,1)
    A=(1+u[:,None]**2+u[None,:]**2)**(-2)
    r,b=nodes(16,4)
    r=(r[:,None]+np.arange(0,R,4)).ravel()
    b=np.repeat(b,R//4)
    X=r[:,None]*u[None,:]
    D=auto(X)*w[None,:]
    osc=lambda x:2*np.sin(1.5*x)*np.sin(0.5*x)
    Q=osc(r[:,None])+2*osc(X)
    return 8*np.sum(b*auto(r)/r**2*np.sum((D@A)*D*Q,axis=1))


if __name__=="__main__":
    M0=pi**2/3/(6*pi)**3
    for n,R in [(24,128),(48,384)]:
        a,b=frequency(n),spatial(n,R)
        print(n,R,"frequency, position, difference, analytic lower bound:",a,b,a-b,M0)
        if not (a>M0 and b>M0 and abs(a-b)<1e-7):
            raise ArithmeticError("overlap diagnostic")
    print("Quadrature only. The analytic bound uses no quadrature.")
