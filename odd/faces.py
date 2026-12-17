"""Exact rational face verifier. Run next to faces.txt; standard library only."""
from fractions import Fraction as Q
from pathlib import Path
from math import isqrt

prefix=(1000,1569,2042,2462,2847,3205,3543,3864,4171,4467,4752,5029,5297,
        5559,5814,6063,6307,6545,6779,7009,7235,7457,7676,7891,8103,8313,
        8519,8723,8924,9123,9319,9514)
targets=((2035,100),(2075,90),(2115,80),(2155,70),(2235,50),(2333,25),(2390,10))
kappa=Q(4098,10000)
dy=Q(1,500)


def demand(ok, reason):
    if not ok:
        raise ValueError(reason)


def h(j):
    return Q(prefix[j-1] if j<=32 else 290*j+234,1000)


def heat(s,y):
    d=10**12
    upper=Q(isqrt(int(y*d*d))+1,d)
    demand(upper*upper>=y,"sqrt")
    return 1-kappa*s*upper


def face(x,y,s,f,data):
    v,a,b=data
    demand(v>=-1,"negative edge")
    if v==0:
        demand(x==1 and a==b==0,"kinetic face")
        return None
    terminal=(v==-1)
    r,m=(0,Q(1)) if terminal else (1,Q(v,10000))
    eps,c=Q(a,10**10),Q(b,10**10)
    H=heat(s,y if terminal else y+dy)
    demand(eps>0 and c>0 and H>0,"parameters")
    M=(c*y-f*f/(4*eps))/x
    demand(M>0,"affine support")
    # F(j)+c*h(j) decreases for all j>=128.
    demand(290*c-1000*r-m*H*(234+290*257)<=0,"tail")
    worst=max(eps*((r+m*t)/j)**2-r*j-m*H*j*t+c*t
              for j,t in ((j,h(j)) for j in range(1,129)))
    demand(worst<M,"spectral support")
    return (M-worst)*x,H

def rows():
    record=Path(__file__).with_name("faces.txt").read_text()
    demand(record.startswith("row "),"initial header")
    for chunk in record[4:].split("row "):
        header,*lines=chunk.splitlines()
        yield tuple(map(int,header.split())),[tuple(map(int,s.split())) for s in lines]


def check(header, data):
    size,percent=header
    s,f=Q(size,1000),Q(percent,100)
    x=y=Q(1)
    margins=[]
    for i,entry in enumerate(data):
        demand((i==len(data)-1)==(entry[0]==-1),"terminal position")
        result=face(x,y,s,f,entry)
        if result:
            margins.append(result[0])
        if entry[0]==-1:
            demand(y>1,"terminal height")
            return min(margins),result[1]
        x-=Q(entry[0],10000)*dy
        y+=dy
        demand(x>0,"positive endpoint")
    raise ValueError("empty")


if __name__=="__main__":
    cases=list(rows())
    demand(tuple(h for h,_ in cases)==targets,"table")
    for header, data in cases:
        gap,H=check(header,data)
        print(header,len(data),"min margin ~",float(gap),"terminal heat ~",float(H))
    s=Q(61,25)
    demand(s*(1-kappa*s)>Q(1,5000),"last rectangle")
    print("total faces",sum(len(data) for _,data in cases),"plus direct rectangle")
