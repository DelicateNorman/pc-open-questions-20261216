"""Diagnostic, not a certificate: complex perturbations near the classical example."""
from functools import reduce
import numpy as np
from scipy.linalg import block_diag, eigvalsh

I=np.eye(2)
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def kron(ms):
    return reduce(np.kron,ms)

def power(a,p):
    s,u=np.linalg.eigh(a)
    return (u*s**p) @ u.conj().T

def embed(a,i):
    items=[I]*4
    items[i]=a
    return kron(items)

def reduce_to(a,i):
    return np.einsum('auav->uv',a.reshape([2]*8).transpose(
        [k for k in range(4) if k!=i]+[i]+[k+4 for k in range(4) if k!=i]+[i+4]
    ).reshape((8,2,8,2)))


def local(G,ms):
    S=kron([power(m,.5) for m in ms])
    R=S @ G @ S
    R/=R.trace()
    blocks=[reduce_to(R,i) for i in range(4)]
    ops=[]
    metrics=[]
    for i,r in enumerate(blocks):
        h=power(r,.5)
        X=[x-I*(r @ x).trace() for x in pauli]
        metrics.append(np.array([[(h @ x @ h @ y).trace().real for y in X] for x in X]))
        ops.extend(embed(x,i) for x in X)
    cov=np.einsum('ijk,lkj->il',R @ np.array(ops),np.array(ops)).real
    for i in range(4):
        cov[i*3:i*3+3,i*3:i*3+3]=0
    return eigvalsh(cov,block_diag(*metrics))


def probe(G,ms,rng):
    # Test the actual transmitted score, including conjugation and normalization.
    i=1
    S=[power(m,.5) for m in ms]
    R=kron(S) @ G @ kron(S)
    Z=R.trace()
    R/=Z
    scores=rng.normal(size=(4,3)) @ pauli.reshape((3,4))
    scores=scores.reshape((4,2,2))
    scores=np.array([x-I*(x @ reduce_to(R,j)).trace() for j,x in enumerate(scores)])
    direction=np.array([h @ x @ h for x,h in zip(scores,S)])
    def before(ms):
        args=list(ms)
        args[i]=I
        return reduce_to(G @ kron(args),i)
    B=before(ms)
    rho=reduce_to(R,i)
    other=(power(B,.5) @ ms[i] @ power(B,.5)/Z).T
    U=power(rho,-.5) @ S[i] @ power(B,.5)/np.sqrt(Z)
    step=2e-5
    def normalized(t):
        b=before(ms+t*direction)
        return b.T/b.trace()
    D=(normalized(step)-normalized(-step))/(2*step)
    h=power(normalized(0),-.5)
    X=h @ D @ h
    X-=I*(X @ other).trace()
    Y=U @ X.T @ U.conj().T
    root=power(rho,.5)
    def pairing(w):
        return (root @ w @ root @ Y).trace()
    delta=sum(embed(x,j) for j,x in enumerate(scores) if j!=i)
    err=max(abs(pairing(w)-(R @ embed(w,i) @ delta).trace()) for w in pauli)
    h=power(other,.5)
    return max(err,abs(pairing(Y)-(h @ X @ h @ X).trace()))


if __name__=="__main__":
    rng=np.random.default_rng(52)
    G0=np.eye(16)
    P=G0[:,[0,15]]
    identity=np.array([I/2]*4)
    for kappa in [4.99,5,5.01]:
        high=local(G0+(kappa-1)*P @ P.T,identity)[-1]
        if abs(high-3*(kappa-1)/(kappa+7))>1e-10:
            raise ArithmeticError("classical calibration")
        print("kappa and largest local eigenvalue:",kappa,high)
    for scale in [.002,.02,.2,1.]:
        low,high,error=0,0,0
        for _ in range(80):
            z=rng.normal(size=P.shape)+1j*rng.normal(size=P.shape)
            u,_=np.linalg.qr(P+scale*z)
            G=G0+3.99*u @ u.conj().T
            vec=rng.normal(size=(4,3))*scale
            vec/=1+np.linalg.norm(vec,axis=1,keepdims=True)
            ms=(I+.65*np.einsum('ij,jab->iab',vec,pauli))/2
            vals=local(G,ms)
            low=min(low,vals[0])
            high=max(high,vals[-1])
            error=max(error,probe(G,ms,rng))
        if not error<1e-7:
            raise ArithmeticError("Jacobian mismatch")
        print("scale, local extremes and transport discrepancy:",scale,low,high,error)
