"""Floating-point stress tests, not part of either exact certificate."""
import numpy as np
from scipy.linalg import eigvalsh, svdvals
from verify import calibration, TESTS

rng=np.random.default_rng(58691)
nodes=(1,3,5,7,9,11,13,15,17)
tol=2e-8


def need(c):
    if not c:
        raise ArithmeticError("matrix diagnostic failed")


def data(S,J):
    dagger=S.conj().T
    I=np.eye(len(J))
    mu=eigvalsh(J+dagger @ J @ S,I+dagger @ S)
    t=np.sort(1-mu**2)[::-1].clip(0,1)
    s=svdvals((S-J @ S @ J)/2)
    need(svdvals(S)[0]<=1+tol)
    need(np.all(s*s<=t+tol))
    need(np.all(t<=(2*s/(1+s*s))**2+tol))
    # By QR on the two graphs rather than inverse square roots.
    A=np.linalg.qr(np.vstack((I,S)),mode="complete")[0]
    H=np.linalg.qr(np.vstack((I,J @ S @ J)),mode="reduced")[0]
    need(np.max(abs(svdvals(A[:,len(J):].conj().T @ H)**2-t))<tol)
    return t


def check(S,J):
    t={r:data(S[r],J) for r in nodes}
    z=np.sqrt(t[1])/(1+np.sqrt(1-t[1]))
    for i,j,k,l,M in TESTS:
        b,L,_=map(float,calibration(i,j,k,l,M))
        v=1-2/(i+1)
        w=1-2/(j+1)
        p=(1-v*v)*w*(1-v*w)/(w-v)
        q=(1-w*w)*v*(1-v*w)/(w-v)
        need(svdvals(S[1]-p*S[i]+q*S[j])[0]<=b+tol)
        lhs=np.minimum(float(M),L*np.maximum(0,z-b)**2).sum()
        rhs=sum(np.minimum(float(M),float(price)*t[r]).sum()
                for r,price in ((i,k),(j,l)))
        need(lhs<=rhs+tol)
    for r in nodes[:-1]:
        d=np.log((r+2)/r)
        qa=np.arctanh(np.sqrt(t[r].clip(0,1-1e-13)))
        qb=np.arctanh(np.sqrt(t[r+2].clip(0,1-1e-13)))
        need(np.max(abs(qa-qb))<=d+1e-5)
    return t


def main():
    I2=np.eye(2)
    X=I2[::-1]
    J=np.diag([1,-1])
    for i,j,*_ in TESTS:
        # Exact zeros on both price nodes, repeated transmissions elsewhere.
        check({r:X*((i-r)*(j-r)/((i+r)*(j+r))) for r in nodes},J)
    check({r:I2 for r in nodes},J)
    count=0
    for seed in range(120):
        n=2+seed%11
        m=n+3
        left=1+seed%(n-1)
        J=np.diag([1]*left+[-1]*(n-left))
        L=rng.normal(size=(m,n))
        H=rng.normal(size=(m,m))
        if seed%2:
            H=H+1j*rng.normal(size=(m,m))
            L=L+1j*rng.normal(size=(m,n))
        if seed%3==0:
            L[:,-1]=L[:,0]
        H=(H+H.conj().T)*10
        L=L*10**rng.uniform(-1,1)
        S={r:np.eye(n)-2*L.conj().T @ np.linalg.solve(
            r*np.eye(m)+1j*H+L @ L.conj().T,L) for r in nodes}
        t=check(S,J)
        if seed%2==0:
            # Singlet: compare the full BdG determinant identity directly.
            def ratio(phi):
                phase=np.where(np.diag(J)>0,1,np.exp(1j*phi))
                d=(L*phase) @ L.T
                B=np.block([[H,d],[d.conj().T,-H]])
                return abs(np.linalg.det(1j*np.eye(2*m)-B))
            leftside=ratio(1.5)/ratio(0)
            rightside=np.sqrt(np.prod(1-t[1]*np.sin(.75)**2))
            need(abs(leftside-rightside)<tol)
            count+=1
    print("123 Schur cases at 9 frequencies;",count,"BdG checks")


if __name__=='__main__':
    main()
