"""Sanity checks: dense Pauli Hamiltonian, unpurified mixture and longer sparse evolution."""
import numpy as np
from scipy.sparse import eye,kron,csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import xlogy
from functools import reduce
from fractions import Fraction
import json

X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
bond=sum(w*np.kron(P,P) for w,P in zip([1,1,3],[X,Y,Z])).real/4
trip=np.array([0.,1.,1.,0.])/np.sqrt(2)
def chain(n):
    return sum(kron(kron(eye(2**i),csr_matrix(bond)),eye(2**(n-2-i)),format='csr')
               for i in range(n-1))
def entropy(rho):
    p=np.linalg.eigvalsh(rho)
    assert p[0]>-1e-12 and abs(p.sum()-1)<1e-12
    p=np.maximum(0,p)
    return -xlogy(p,p).sum()

def run():
    A,B=np.kron(np.eye(2),bond),np.kron(bond,np.eye(2))
    c=A@B-B@A
    assert np.array_equal(16*c@c@c,-19*c) and np.count_nonzero(c)
    print('commutator norm squared',Fraction(np.linalg.norm(c,2)**2).limit_denominator())
    left=np.kron(trip,trip)
    rho=np.kron(np.outer(left,left),np.eye(16)/16)
    d,U=np.linalg.eigh(chain(8).toarray())
    L=6
    seed=np.kron(reduce(np.kron,[trip]*(L//2))[:,None],np.eye(2**L)/np.sqrt(2**L))
    H=chain(2*L)
    for _,p,q,N,lo,hi in json.load(open('samples.json')):
        t=p/q
        W=(U*np.exp(-1j*t*d))@U.conj().T
        s=entropy(np.trace((W@rho@W.conj().T).reshape(16,16,16,16),axis1=1,axis2=3))
        R=expm_multiply(-1j*t*H,seed).reshape(2**L,-1)
        z=entropy(R@R.conj().T)
        print(p,q,'L4 %.13f L6 %.13f'%(s,z))
        assert lo/1e6<s/t<hi/1e6 and lo/1e6<z/t<hi/1e6
if __name__=='__main__':run()
