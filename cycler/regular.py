"""Independent, NON-rigorous check using a regularized Hamiltonian and DOP853."""
import numpy as np
from scipy.integrate import solve_ivp


def section(a, C, b=0.0):
    # x+1/2 + i y = (p+i q)^2.  Hamiltonian K=r(H+C/2).
    q = np.sqrt(-a-.5)
    v = -np.sqrt(a*a-1/(a+.5)+1/(.5-a)-C-b*b)
    start = np.asarray([0.,q,2*q*(v+a),-2*q*b,0.,1,0,0,1], dtype=complex)

    def vector(s, w):
        p,q,P,Q,t,z,d,f,g = w
        r=p*p+q*q
        dist=np.sqrt(1-2*(p*p-q*q)+r*r)
        p1=P/4+q*(r+.5)/2
        q1=Q/4-p*(r-.5)/2
        P1=-p*q*P+((r-.5)/2+p*p)*Q+p/dist-r*p*(r-1)/dist**3-C*p
        Q1=-((r+.5)/2+q*q)*P+p*q*Q+q/dist-r*q*(r+1)/dist**3-C*q
        h=-r*(r**-3+dist**-3)/2
        return np.array([p1,q1,P1,Q1,r,r*d,h*z,r*g,h*f])

    def stop(s,w):
        p,q=w[:2]
        return (p*p-q*q-.5).real

    stop.terminal=True
    sol=solve_ivp(vector,(0.,12.),start,events=stop,
                  method='DOP853',rtol=7e-14,atol=2e-15)
    if sol.status != 1:
        raise ArithmeticError('no regularized quarter crossing')
    p,q,P,Q,t,z,d,f,g=sol.y[:,-1]
    r=p*p+q*q
    x=p*p-q*q-.5
    y=2*p*q
    u=(p*P-q*Q)/(2*r)+y
    v=(q*P+p*Q)/(2*r)-x
    # Remove the imaginary event-time shift to first order.
    dv=y-2*u-y*(r**-3+((x-.5)**2+y*y)**(-1.5))/2
    return (np.array([y,v,t])-x/u*np.array([v,dv,1]),
            np.array([[z,f],[d,g]]))


def jac(a,c):
    s=1e-20j
    return np.column_stack([section(a+s,c)[0].imag,
                            section(a,c,s)[0].imag,
                            section(a,c+s)[0].imag])/s.imag


def index(mat):
    R=np.diag([1.,-1.])
    h=R @ np.linalg.inv(mat) @ R @ mat
    return np.trace(h @ h).real/2


def main():
    # Seed rounded independently from the verification box.
    a,c=-.5150314471971521,3.6340601551749856
    point,W=section(a,c)
    J=jac(a,c)
    d=1e-6
    def diff(d):
        return (jac(a+d,c)[1,0]-jac(a-d,c)[1,0])/(2*d)
    faa=(4*diff(d/2)-diff(d))/3
    values=[point[1].real,point[2].real,J[1,0],J[0,1],J[1,2],faa,index(W)]
    print('F, time, F_A, b, F_C, F_AA, vertical index:', *values)
    np.testing.assert_allclose(values, [0,.749763910286685,0,.045966866371,
                                      2.56317526938,1503.34928366,-.95376395060],
                               atol=2e-9,rtol=1e-8)
    for mat in (W,J[:2,:2]):
        np.testing.assert_allclose(np.linalg.det(mat),1,atol=2e-9,rtol=0)
    a,c=-.519689929077496,3.6284  # Journal Table I
    point,W=section(a,c)
    J=jac(a,c)
    values=[point[1].real,4*point[2].real,index(J[:2,:2]),index(W)]
    print('Table I: F, period, planar and vertical indices:', *values)
    np.testing.assert_allclose(values[:2],[0,2.930671187154082],atol=1e-9,rtol=0)
    np.testing.assert_allclose(values[2:],[-.5989,-.8281],atol=5e-5,rtol=0)


if __name__=='__main__':
    main()
