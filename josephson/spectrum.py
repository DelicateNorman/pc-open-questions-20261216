"""Diagnostic only: evaluate the finite BdG free energy, without Matsubara sums."""
import mpmath as m
from example import E,W

m.mp.dps=65
n=len(E)
e=m.diag([m.mpf(x)/100 for x in E])
v=m.matrix([m.sqrt(m.mpf(y)/100) for y in W])
d=v*v.T


def free(phi):
    B=m.zeros(2*n)
    B[:n,:n]=e
    B[n:,n:]=-e
    B[:n,n:]=d
    B[n:,:n]=d*m.exp(-1j*phi)
    eps=m.eighe(B*B.H,eigvals_only=True)
    return -2/m.pi*sum(m.log(2*m.cosh(m.pi*m.sqrt(x)/2)) for x in eps)


if __name__=='__main__':
    h=m.mpf('1e-8')
    base=free(0)
    a,b=[(free(z)-base)/z**2 for z in (h,2*h)]
    result=12*(b-a)/(h**2*(4*a-b))
    print('spectral diagnostic:',m.nstr(result,16))
    if not m.mpf('0.02063885')<result<m.mpf('0.02063886'):
        raise ArithmeticError("spectral mismatch")
