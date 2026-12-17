"""Independent floating-point diagnostics. The proof does not depend on tolerances."""
import json
from pathlib import Path
from math import pi,cos,sin,asin,acos,acosh,sqrt,log
import cmath
from scipy.integrate import quad
import numpy as np
from verify import finite, prediction, rational

theta=1.95*pi
alpha=.25
def potentials(E):
    x,y=E.real,E.imag
    h=sqrt(1-y*y)
    p,q=acos((x+h)/(2*alpha)),acos((x-h)/(2*alpha))
    u,v=(pi/2-asin(y))/theta,(3*pi/2+asin(y))/theta
    def growing(t):
        z=(E-1j*cmath.exp(1j*theta*t))/(2*alpha)
        return acosh(max(1,(abs(z-1)+abs(z+1))/2))
    def integrate(f,l,r):
        return quad(f,l,r,epsabs=1.e-13,epsrel=1.e-13)[0]
    a,b,c=(integrate(growing,l,r) for l,r in [(0,u),(u,v),(v,1)])
    # Use the inverse log directly on the two exterior portions.
    def height(t):
        return -cmath.log((E-2*alpha*cos(t))/1j).real/theta
    first=-integrate(height,0,p)
    last=-integrate(height,q,pi)
    base=log(alpha)+a+b+c
    return {word:base-2*cost for word,cost in [
        ("RDR",a+c),("DRD",b),("DDR",first+c),("RDD",a+last),("DDD",first+last)]}


def derivatives(E):
    def fd(step):
        a,b,c,d=[potentials(E+z*step) for z in (1,-1,1j,-1j)]
        return {k:((a[k]-b[k])-1j*(c[k]-d[k]))/(2*step) for k in a}
    h,g=fd(2e-5),fd(1e-5)
    delta=cmath.sqrt(E**2-4*alpha**2)
    root=(E+delta)/(2*alpha)
    def endpoint(t):
        p=cmath.acos((E-1j*cmath.exp(1j*t*theta))/(2*alpha))
        z=cmath.exp(1j*p)
        return (z-root)/(root*z-1)
    scale=1j*theta*delta
    sign={"D":-1,"R":1}
    w={k:(4*g[k]-h[k])/3 for k in g}
    # The two double-boundary-D histories are DRD and DDD.
    errors=[abs(1+cmath.exp(scale*(w["DRD"]-w["DDD"])/2))]
    for k in g:
        predicted=endpoint(1)**sign[k[-1]]/endpoint(0)**sign[k[0]]
        errors.append(abs(cmath.exp(scale*w[k])/predicted-1))
    return max(errors)

def matrix(E,n):
    # Dense factorization, no three-term recurrence.
    k=np.arange(n)
    off=np.full(n-1,-alpha)
    m=np.diag(E-1j*np.exp(1j*theta*k/n))+np.diag(off,1)+np.diag(off,-1)
    return np.linalg.slogdet(m)[1]/n

if __name__=="__main__":
    for c in json.loads(Path(__file__).with_name("examples.json").read_text()):
        x,y=c["real"],c["imag"]
        E=x[0]/x[1]+1j*y[0]/y[1]
        f,costs=prediction(rational(x),rational(y))
        err=max(abs(v-float(f-2*costs[k])) for k,v in potentials(E).items())
        df=derivatives(E)
        dm=max(abs(matrix(E,n)-float(finite(x,y,n))) for n in (7,16,27))
        print(E,"potentials",err,"exponential tests",df,"dense log det",dm)
        assert err<2.e-10 and df<1.e-6 and dm<1.e-8
