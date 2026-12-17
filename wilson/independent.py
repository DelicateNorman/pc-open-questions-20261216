"""Diagnostics in the original frequency variable. No operator matrices from verify.py."""
import numpy as np
import json

def run(M,L):
    nodes=json.load(open('witness.json'))
    c=np.array([v for _,v in nodes],dtype=float)
    c=c/np.linalg.norm(c,axis=1)[:,None]
    y=np.array([s for s,_ in nodes])[:,None]/10**6
    f=np.arange(-M*L,M*L)/M
    h=np.exp(-np.pi*f**2/2)
    hprev=0
    even=[]
    for i in range(119):
        if i%2==0:even.append(h)
        hprev,h=h,(np.sqrt(2*np.pi)*f*h-np.sqrt(i)*hprev)/np.sqrt(i+1)
    u=c@even
    Hu=(c*(4*np.arange(60)+1))@even
    Au=(1-y)*Hu+2*y*np.pi*f*f*u
    X=[u]+[(np.roll(u,i*2*M,axis=1)+np.roll(u,-i*2*M,axis=1))/2 for i in range(1,4)]
    Y=[np.cos(2*np.pi*i*f) for i in range(4)]
    Au+=(.4689576-.85*y)*X[1]+(.4689576+.85*y)*Y[1]*u+.11042868*X[1]*Y[1]
    Au-=.0118604*(X[2]+u*Y[2])+.00232644*(X[2]*Y[1]+X[1]*Y[2])+.00011003*X[2]*Y[2]
    Au+=.00020371*(X[3]+u*Y[3])+.00005348*(X[3]*Y[1]+X[1]*Y[3])
    mu=(Au*u).sum(axis=1,keepdims=True)/M
    var=((Au-mu*u)**2).sum(axis=1,keepdims=True)/M
    beta=5*np.sqrt(1-y*y)-1.2
    lower=mu-var/(beta-mu)
    s=(y[1:]+y[:-1])/2
    gaps=[(lower[a:len(s)+a]-1.0203726701*(1-y[a:len(s)+a]*s)/np.sqrt(1-s*s)).min() for a in [0,1]]
    print(M,L,'central mean and variance',mu.item(0),var.item(0),'min tangent margin',float(min(gaps)))
    assert min(gaps)>5e-11 and abs(var.item(0)-9.1594e-13)<2e-17
    # Direct FFT in the original frequency variable after cyclic correction.
    z=np.fft.fft(u[0].reshape(L,2,M),axis=0)
    w=np.fft.ifft(z/np.linalg.norm(z,axis=1,keepdims=True),axis=0).real.ravel()
    rho=max(abs((w*np.roll(w,2*j*M)).reshape(-1,M).sum(axis=0)-(j==0)).max() for j in range(L))
    T=np.fft.fftfreq(w.size,1/M)
    st=np.linalg.norm(T*np.fft.fft(w)/M)/np.sqrt(2*L)
    sf=np.linalg.norm(w*f)/np.sqrt(M)
    J=4*np.pi*st*sf
    print('cyclic max defect',rho,'normalized J',J,'distance',np.linalg.norm(w-u[0])/np.sqrt(M))
    assert rho<1e-12 and 1.0203726701<J<1.0203726703

if __name__=='__main__':
    run(96,30)
    run(192,42)
