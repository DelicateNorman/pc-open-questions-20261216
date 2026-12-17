"""Floating-point stress tests only. NumPy 2.5.5, SciPy 1.18.1."""
import numpy as np
from scipy.special import sph_harm_y, roots_legendre


def audit(n, A, j, order):
    s, w = roots_legendre(n)
    theta, phi = np.meshgrid(np.arccos(s), np.pi*np.arange(2*n)/n)
    weight = np.tile(w/(4*n),2*n)
    th, ph = theta.ravel(),phi.ravel()
    st,ct,sp,cp = np.sin(th),np.cos(th),np.sin(ph),np.cos(ph)
    x = np.array([st*cp,st*sp,ct])
    dtheta = np.array([ct*cp,ct*sp,-st])
    dphi = np.array([-sp,cp,0*sp])
    # The physical frequency solves A^T p = x.
    p = np.linalg.solve(A.T,x)
    D,z = (p*p).sum(0),p[2]
    v = np.linalg.solve(A,np.array([0.,0.,1.]))
    M = np.linalg.inv(A.T @ A)
    if np.max(np.abs(z-v @ x))+np.max(np.abs(D-(x*(M @ x)).sum(0)))>3e-14:
        raise ArithmeticError("affine frequencies")
    f,grad = sph_harm_y(j,order,th,ph,diff_n=1)
    f,grad = f.real,grad.real
    norm = np.sqrt(weight @ (f*f))
    f,grad = f/norm,grad/norm
    Hprime = j*x*f+dtheta*grad[:,0]+dphi*(grad[:,1]/st)
    left = weight @ (z*f/D*(v @ Hprime))
    common = weight @ ((f*f/D)*((j+0.5)*z*z-0.5*(v @ v)))
    last = weight @ (z*(v @ M @ x)*f*f/(D*D))
    return abs(left-common-last),abs(left-common+last)


def elasticity():
    count = 0
    worst = 0.
    broken = 0.
    for mu,lam in [(1.,-0.66),(1.,0.),(1.2,3.1)]:
        for a,d in [(0.,1.),(1.,-1.),(1.,1.),(1.,9.*mu/(lam+mu)),(-2.,-.5)]:
            b = (lam+mu)/(lam+2*mu)
            t = a*mu/((lam+mu)*d)
            S = np.diag([a,a,a+d])
            for q in map(np.array,[[1.,0.,0.],[0.,0.,1.],[1.,-2.,3.],[-3.,2.,.01]]):
                r = q @ q
                B = mu*r*np.eye(3)+(lam+mu)*np.outer(q,q)
                direct = np.linalg.solve(B,S @ q)
                term = d*np.array([0.,0.,q[2]])/r
                potential = b*d*q*((q[2]**2/r)-t)/r
                worst = max(worst,np.linalg.norm(direct-(term-potential)/mu))
                broken = max(broken,np.linalg.norm(direct-(term+potential)/mu))
                count += 1
    print("elastic symbol solves:",count,"max error",worst,"flipped sign",broken)
    if not worst<2e-13 or broken<0.1:
        raise ArithmeticError("Navier symbol")


if __name__ == "__main__":
    elasticity()
    for n in [64,96]:
        vals = [audit(n,A,j,m) for A in [
            np.eye(3),np.diag([1.6,1.6,0.8]),
            np.array([[1.,.3,-.2],[.3,1.1,.1],[-.2,.1,1.3]]),
            np.array([[1.,.2,.4],[-.2,1.4,.3],[.1,-.25,1.1]])]
                for j in [3,6,11,16] for m in [0,1,j-1,j]]
        good,bad = np.max(vals,axis=0)
        print(n,len(vals),"sphere integrations: max error",good,"flipped sign",bad)
        if not good<2e-10 or bad<0.01:
            raise ArithmeticError("sphere integration by parts")
