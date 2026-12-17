"""Angular IBP test on a frustrated three-site ring with a probe."""
import numpy as np


def probe(beta,h,t):
    # Periodic quadrature: 18 nodes per spin, 128 values of field angle 0.
    grid = np.arange(18)*2*np.pi/18
    spin = np.array(np.meshgrid(grid,grid,grid)).reshape(3,-1)
    bonds = np.array([.64,-.17,2.36])
    interaction = np.cos(spin-np.roll(spin,-1,axis=0)-bonds[:,None]).sum(axis=0)
    phi = np.arange(128)*2*np.pi/128
    fields = np.array([phi,0*phi+.22,0*phi-1.36])
    bias = .39
    A = np.cos(fields-bias)
    Y = -np.sin(fields-bias)
    rad = np.cos(spin[:,None,:]-fields[:,:,None])
    tan = np.sin(spin[:,None,:]-fields[:,:,None])
    projected = Y[:,:,None]*tan
    logits = beta*(interaction + (h*rad+t*projected).sum(axis=0))
    density = np.exp(logits)
    free = np.log(density.mean(axis=1))/beta
    density /= density.sum(axis=1,keepdims=True)
    lhs = np.mean(A[0]*free)
    leading = h*np.mean((density*projected[0]).sum(axis=1))
    correction = -A[0,:,None]*tan[0]-Y[0,:,None]*rad[0]
    corr = t*np.mean(Y[0]*(density*correction).sum(axis=1))
    print("probe",t,"score",lhs,"leading",leading,"correction",corr)
    assert abs(lhs-leading-corr)<1.e-12 and abs(corr)<=abs(t)
    if t:
        assert abs(lhs-leading)>1.e-4


if __name__ == "__main__":
    for t in (0.,.15,-.3):
        probe(.87,.73,t)
