"""Find rational witnesses numerically. This is not part of the proof."""
import json
import numpy as np
from scipy.special import eval_genlaguerre, gammaln
from pathlib import Path

def block(j,k,N):
    q=np.arange(0,2*N,2)
    m,n=np.minimum.outer(q,q),np.maximum.outer(q,q)
    arg=np.sqrt(2*np.pi)*(j+1j*k)
    t=abs(arg)**2
    return np.exp(-t/2+(gammaln(m+1)-gammaln(n+1))/2)*np.real(arg**(n-m))*eval_genlaguerre(m,n-m,t)

def operators(N):
    H=np.diag(4*np.arange(N)+1)
    L=np.diag(np.sqrt(np.arange(1,2*N-1,2)*np.arange(2,2*N,2)),1)
    A=lambda j,k:block(j,k,N)+block(k,j,N)
    V=(.4689576*A(1,0)+.11042868*block(1,1,N)-.0118604*A(2,0)
       -.00232644*A(2,1)-.00011003*block(2,2,N)+.00020371*A(3,0)+.00005348*A(3,1))
    return H+V,L+L.T-.85*(block(1,0,N)-block(0,1,N))

def generate(N):
    A,B=operators(N)
    points=[0,1]
    while points[-1]<600000:
        points.append(min(600000,points[-1]+max(1,points[-1]//2)))
    data=[]
    for p in points:
        y,U=np.linalg.eigh(A+(p/10**6)*B)
        c=U[:,0]/U[0,0]
        if p==0:c[1::2]=0
        print(p,y[0]/np.sqrt(1-(p/10**6)**2))
        data.append([p,[round(float(z*10**14)) for z in c]])
    return data

if __name__=='__main__':
    Path('witness.json').write_text(json.dumps(generate(60))+'\n')
