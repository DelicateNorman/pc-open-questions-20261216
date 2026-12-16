"""Separate Cartesian rotor calculation and negative controls."""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from witness import demand, orbit, side
from check_boxes import parse
from tempfile import TemporaryDirectory


def direct(i,j,n,sign):
    t=(j-n)/n
    y=np.pi*i/(2*n)
    w=sign*np.sqrt(3.5+2*np.cos(y))
    p=w*np.sqrt(1-t*t)
    q=w*np.sqrt(3)*t
    ic=[y/3,y/3,-2*y/3,q/3+p,q/3-p,-2*q/3]

    def force(t,u):
        d=u[None,:3]-u[:3,None]
        return np.r_[u[3:],np.sin(d).sum(axis=1)]

    def event(k):
        return lambda t,u:np.sin((u[(k+1)%3]-u[(k+2)%3])/2)

    res=solve_ivp(force,[0,7],ic,events=[event(k) for k in range(3)],
                  method="DOP853",rtol=2e-12,atol=2e-14,max_step=.05)
    demand(res.success)
    hits=sorted((t,str(k+1)) for k,ts in enumerate(res.t_events) for t in ts if t>1e-10)
    demand(len(hits)>=3)
    return "".join(x[1] for x in hits[:3])


def reject(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise RuntimeError("failed to reject")


if __name__=="__main__":
    covered=set()
    for line in Path(__file__).with_name("seeds.txt").read_text().splitlines():
        target,i,j,n=line.split()
        args=tuple(map(int,(i,j,n)))
        z=direct(*args,-1)[::-1]+"3"+direct(*args,1)
        demand(min(orbit(z))==target)
        covered.update(orbit(z))
    demand(len(covered)==186 and not covered.intersection(orbit("1231231")))
    reject(side,0,1,10,1)
    reject(side,1,20,10,1)
    reject(demand,"1231231" in covered)
    with TemporaryDirectory() as d:
        p=Path(d)/"invalid"
        a=1609*2**42//256
        row=f"box {a//32} {a//64} {a//32} {a//64} 13\n"
        for s in [row,row*128,row.replace(" 13\n"," 0\n"),row.replace(str(a//32),str(a//32+1))]:
            p.write_text(s)
            reject(parse,p)
    print("Cartesian replay:",len(covered),"words; 7 negative controls rejected")
