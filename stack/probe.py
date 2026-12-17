"""Local exploration for equal proportions w=1±delta; output scaled J=48^2 J."""
import numpy as np
from scipy.optimize import minimize


def metrics(h,delta):
    d=np.array([1.,-1.]*(h.shape[-1]//2))
    def prior(x):
        return np.cumsum(x,axis=-1)-x
    def mean(x):
        return np.sum(h*x,axis=-1,keepdims=True)
    z=prior(h*d)
    z=z-mean(z+h*d/2)
    f=prior(z*h+d*h*h/2)
    f=f-mean(f+z*h/2+d*h*h/6)
    a=mean(z*z+z*h*d+h*h/3)
    B=mean((4-delta*d)*(f*f+f*z*h+(z*z+d*f)*h*h/3+z*d*h**3/4+h**4/20))
    return 48*a,48**2*B


def solve(n,F,delta,tries=6):
    def jac(fn):
        return lambda h:fn(h+1e-22j*np.eye(2*n)).imag.T/1e-22
    def val(h):
        return metrics(h,delta)[1][...,0]
    def err(h):
        return np.stack((np.sum(h[...,::2],axis=-1)-.5,
                         np.sum(h[...,1::2],axis=-1)-.5,
                         metrics(h,delta)[0][...,0]-F),axis=-1)
    rng=np.random.default_rng(1521+n)
    out=[]
    for _ in range(tries):
        h=rng.dirichlet(np.ones(n),size=2).T.ravel()/2
        p=minimize(val,h,method='SLSQP',jac=jac(val),constraints=[dict(type='eq',fun=err,jac=jac(err))],
                   bounds=[(0.,.5)]*len(h),options={'ftol':2e-12,'maxiter':220})
        if p.success and max(abs(err(p.x)))<1e-9:
            out.append(p)
    return min(out,key=lambda p:p.fun,default=None)


if __name__ == "__main__":
    print("Exploratory only: zero widths allowed, values rounded, local minima.")
    for F in (0.2, 0.14, 0.10, 0.075, 0.05):
        N=int(np.ceil(F**(-0.5)))
        for d in (0.1, 0.5, 0.9):
            row=[]
            for n in (N,N+1,N+2):
                p=solve(n,F,d,tries=12)
                row.append(None if p is None else (round(float(p.fun),10),
                                                    int(np.sum(p.x>1e-6))))
            print("F, delta, N; (J, non-tiny widths) for N,N+1,N+2:",F,d,N,row)
