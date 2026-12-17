"""Finite trajectory diagnostics. No fit or inference about a phase from these samples."""
import numpy as np
from math import log,pi
rng=np.random.default_rng(918284)

def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    d=np.diag(r)
    return q*(d/np.abs(d))

def run(L,D):
    shape=(D,)*L
    v=np.zeros(shape,complex)
    v.flat[0]=1
    raw=v.copy()
    weight=0.
    for t in range(2*L):
        for i in range(t%2,L-1,2):
            U,V=haar(D**2),haar(D**2)
            left,right=D**i,D**(L-i-2)
            x=U@np.moveaxis(v.reshape(left,D*D,right),1,0).reshape(D*D,-1)
            x.reshape(D,D,-1)[:,1:,:]=0
            x=V@x
            weight+=2*log(np.linalg.norm(x))
            v=np.moveaxis(x.reshape(D*D,left,right),0,1).reshape(shape)
            v/=np.linalg.norm(v)
            # Independent raw contraction using the surviving rows and columns.
            gate=V[:,::D]@U[::D,:]
            raw=np.einsum('bj,ajc->abc',gate,raw.reshape(left,D*D,right)).reshape(shape)
    assert np.linalg.norm(raw/np.linalg.norm(raw)-v)<1e-11
    assert abs(2*log(np.linalg.norm(raw))-weight)<1e-10
    mat=v.reshape(D**(L//2),-1)
    vals=np.linalg.svd(mat,compute_uv=False)
    purity=sum(vals**4)
    assert abs(purity-np.linalg.norm(mat@mat.conj().T)**2)<1e-11
    rank=D**(L//4+1)
    assert np.count_nonzero(vals>1e-11)==rank
    return purity,weight,vals[rank-1]

if __name__=='__main__':
    for D in [2,3]:
        for L in [2,4,6,8]:
            sample=np.array([run(L,D) for _ in range(10)])
            print('D,L',D,L,'least retained singular value',sample[:,2].min())
    x,w=np.polynomial.legendre.leggauss(70)
    r=(1+x)/2
    actual=-np.dot(w,3*r*r*np.log((1+r*r)/2))/2
    assert abs(actual-(pi/2-4/3))<1e-13 and actual>log(5/4)
    print('qubit pair: mean of log vs log after average',actual,log(5/4))
