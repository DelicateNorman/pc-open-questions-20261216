"""Independent numerical checks on the original square lattice (not proof by sampling)."""
from math import sqrt,pi
import numpy as np
from scipy.special import eval_hermite

def run(N,L):
    dx=1/(sqrt(2)*N)
    x=np.arange(-L*N,L*N)*dx
    freq=np.fft.fftfreq(x.size,dx)
    p=np.zeros_like(x)
    for d,c in enumerate((1,-.0015,-3e-6,-2e-10,-2e-13)):
        p+=c*eval_hermite(4*d,sqrt(2*pi)*x)*np.exp(-pi*x*x)
        z=np.fft.fft(p.reshape(L,2,N),axis=0)
        phi=np.fft.ifft(z/np.linalg.norm(z,axis=1,keepdims=True),axis=0).real.ravel()
        phi/=np.linalg.norm(phi)*sqrt(dx)
        width=np.linalg.norm(phi*x)*sqrt(dx)
        spectrum=np.fft.fft(phi)*dx
        dual=np.linalg.norm(spectrum*freq)/sqrt(x.size*dx)
        assert abs(width-dual)<1e-12
        defect=max(abs((np.roll(phi,2*j*N)*phi).reshape(-1,N).sum(axis=0)/sqrt(2)-(j==0)).max()
                   for j in range(L))
        print(N,L,4*d,'product %.16f defect %.2g'%(width*dual,defect))
        assert defect<1e-12
    assert abs(width*dual-.081198745437319)<1e-14

if __name__=='__main__':
    run(64,32)
    run(160,50)
