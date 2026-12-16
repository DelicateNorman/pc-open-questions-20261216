"""Check the dyadic partition exactly and all its centers numerically.
Usage: python check_boxes.py boxes.txt   (from ./arc --boxes > boxes.txt)
"""
import sys
import numpy as np

S=2**42
width=1609*S//256


def require(test):
    if not test:
        raise ValueError("invalid partition or control")


def parse(path):
    keys=set()
    data=[]
    area=0
    with open(path) as f:
        for line in f:
            if not line.startswith("box "):
                continue
            y,a,dy,da,k=map(int,line.split()[1:])
            require(0<k<=48 and dy==2*da and da>0 and dy<=width//32)
            m=width//(2*dy)
            require(m & (m-1)==0 and 2*m*dy==width)
            require(y% (2*dy)==dy and a% (2*da)==da)
            require(0<y<width and 0<a<width//4)
            key=m,y//(2*dy),a//(2*da)
            require(key not in keys)
            keys.add(key)
            data.append([y/S,a/S,k])
            area+=4*dy*da
    require(4*area==width**2)
    for m,i,j in keys:
        while m>16:
            m,i,j=m//2,i//2,j//2
            require((m,i,j) not in keys)
    return np.array(data)


def rhs(u):
    x,y,v,w=u
    return np.array([v,w,-np.sin(x)*(2*np.cos(x)+np.cos(y)),-3*np.cos(x)*np.sin(y)])


def replay(data):
    # Ordinary floating point: a separate diagnostic, not used in the proof.
    gap=exit_gap=100.
    err=0.
    for k in sorted(set(data[:,2].astype(int))):
        y,a,_=data[data[:,2]==k].T
        s=np.sqrt(3.5+2*np.cos(y))
        u=np.array([0*y,y,s*np.cos(a),np.sqrt(3)*s*np.sin(a)])
        dt=1/128
        for j in range(k*16):
            v=rhs(u)
            w=rhs(u+dt*v/2)
            z=rhs(u+dt*w/2)
            u=u+(dt/6)*(v+2*w+2*z+rhs(u+dt*z))
            if j+1>=224:
                gap=min(gap,np.maximum(2*u[0],u[1]).min())
        x,y,p,q=u
        m=np.maximum(abs(2*x),abs(x)+abs(y))
        exit_gap=min(exit_gap,m.min()-2*np.pi)
        err=max(err,abs(p*p+q*q/3-2.5-np.cos(2*x)-2*np.cos(x)*np.cos(y)).max())
    print("centers",len(data),"opposite-ray margin",gap,"exit margin",exit_gap,
          "energy error",err,flush=True)
    require(gap>0 and exit_gap>0 and err<1e-6)


if __name__=="__main__":
    grid=parse(sys.argv[1])
    print("complete disjoint interiors",len(grid),"latest step",int(grid[:,2].max()),flush=True)
    replay(grid)
