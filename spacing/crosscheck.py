"""Independent numerical diagnostics on the rounded certificate; no proof by sampling."""
import numpy as np
from scipy.integrate import quad
from pathlib import Path
from math import pi, sqrt

head,*lines=Path(__file__).with_name("rings.txt").read_text().splitlines()
lam=int(head.split()[2])/2**36
rows=[]
for line in lines:
    h,a,w=map(int,line.split())
    rows.extend((h/2**20,b/2**20,w/2**36) for b in (a,-a))
Q=.85**6
R=2.5
cuts=[0,1/12,1/6,.5]
pieces=[(0,1),(-4,4/3),(-2,1)]

def kernel(x):
    return max(0,min(1,max(4/3-4*x,1-2*x)))

def profile(x):
    # Integral of the piecewise affine kernel from x to infinity.
    val=0
    for l,h,(m,b) in zip(cuts,cuts[1:],pieces):
        y=np.clip(x,l,h)
        val+= (h-y)*(b+m/2*(h+y))
    return val

def angle(base,p):
    # Average directly over the three nonzero affine parts.
    def endpoint(t):
        arg=np.divide(t-base,2*p,out=np.zeros_like(base),where=p>0)
        return 2*np.arcsin(np.sqrt(np.clip(arg,0,1)))
    val=np.zeros_like(base)
    for l,h,(m,b) in zip(cuts,cuts[1:],pieces):
        x,y=endpoint(l),endpoint(h)
        val+=((y-x)*(b+m*(base+p))-m*p*(np.sin(y)-np.sin(x)))/pi
    return np.where(p>0,val,np.clip(np.maximum(4/3-4*base,1-2*base),0,1))


def check_ring():
    error=[]
    for a,b,w in rows[::13]:
        s,z=a+.04,b-.21
        v,p=(s-a)**2+(z-b)**2,2*s*a
        raw=quad(lambda t:kernel(v+p*(1-np.cos(t)))/pi,0,pi,
                 epsabs=1e-11,epsrel=1e-11,limit=300)[0]
        error.append(abs(raw-angle(np.array([v]),np.array([p]))[0]))
    assert max(error)<1e-8
    print("independent direct azimuth checks",len(error),"max error",max(error))


volume=quad(lambda r:4*pi*r*r*kernel(r*r),0,1,points=list(map(sqrt,cuts)))[0]
def density(s):
    return Q*(s**-6+6*lam*s**-7)/volume

def radial(r):
    # Numerically integrate the actual tail in physical shell coordinates.
    knots=[r+i*sqrt(t) for t in cuts for i in (-1,1)]
    if r+sqrt(.5)<=R:return 0.
    return quad(lambda s:pi*s/r*density(s)*profile((r-s)**2),
                max(R,r-sqrt(.5)),r+sqrt(.5),points=knots,epsabs=1e-13)[0]


def check_budget():
    used=quad(lambda s:4*pi*s*s*density(s),R,np.inf)[0]
    used+=sum(w*(1-sum(kernel(a*a+(b-t)**2) for t in [-.5,.5]))
              for a,b,w in rows)/2
    def pair(r):
        return r**-12-Q*r**-6
    margin=pair(1)+Q**2/2-lam*pair(1+1e-18j).imag/1e-18-used
    print("numerical cost margin",margin)
    assert abs(margin-.0165579113666)<1e-12

def sweep():
    # Use the exact continuous cap domain at the sample, not the checker table.
    # Simpson integration in the signed radial displacement with a fixed mesh.
    r=np.linspace(1,4.5,56001)
    from scipy.integrate import cumulative_simpson
    def accum(y):
        return cumulative_simpson(y,x=r,initial=0.)
    w=pi*profile((R-r)**2)
    a=accum(w)
    b=accum((R-r)*w)
    t=np.maximum(a,1.e-20)
    lower=np.where(a>1.e-10,a/r*(r+b/t)*density(r+b/t),0.)
    for k in [16000,20000,23100,24000,28000,31500,36900,43000,55000]:
        assert radial(r[k])+1.e-12>=lower[k]
    # Points are on arcs about the positive endpoint, concentrated near contact.
    v=np.linspace(0,1,401)
    radius=1+2.3*v[:,None]**1.7
    angle_grid=np.arccos(-.5/radius)*np.linspace(0,1,433)
    s=(radius*np.sin(angle_grid)).ravel()
    z=np.maximum(0.,.5+radius*np.cos(angle_grid)).ravel()
    gap=np.zeros_like(s)
    for sign in [-1,1]:
        def E(t):
            d=s*s+(z-sign*(.5+t))**2
            return d**-6-Q*d**-3
        gap+=E(0.)-lam*E(1.e-20j).imag/1.e-20
        gap+=np.interp(np.hypot(s,z-sign*.5),r,lower)
    for h,b,w in rows:
        base=(s-h)**2+(z-b)**2
        i=base<.5
        if i.any():
            gap[i]+=w*angle(base[i],2*s[i]*h)
    print(len(gap),"polar samples; minimum numerical slack",gap.min())
    assert gap.min()>0

if __name__=="__main__":
    check_ring()
    check_budget()
    sweep()
