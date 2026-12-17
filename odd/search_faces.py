"""Optional floating search. Writes proposed faces to stdout; no part is trusted."""
from math import sqrt
import numpy as np

h = np.array([1000,1569,2042,2462,2847,3205,3543,3864,4171,4467,4752,5029,5297,
              5559,5814,6063,6307,6545,6779,7009,7235,7457,7676,7891,8103,8313,
              8519,8723,8924,9123,9319,9514]+[290*j+234 for j in range(33,129)])/1000
j = np.arange(1,len(h)+1)
dy = .002
grid = 10**10


def face(x,y,r,m,H,f):
    w = ((r+m*h)/j)**2
    eps = .5*f/np.sqrt(x*np.interp(y/x,h,w))
    eps = np.round(eps*np.array([1,.8,1.2,.6,.45,1.5])*grid)[:,None]/grid
    price = eps*w-j*(r+m*H*h)
    a = f*f/(4*eps)
    b = x*price+a
    # c must exceed all lower constraints and lie below all upper constraints.
    mask = x*h < y
    lo = np.maximum(a[:,0]/y,(b[:,mask]/(y-x*h[mask])).max(axis=1,initial=0))
    mask = x*h > y
    hi = (b[:,mask]/(y-x*h[mask])).min(axis=1,initial=np.inf)
    hi = np.minimum(hi,(r+m*H*(.234+.29*257))/.29)
    c = np.round(.5*(lo+hi)*grid)/grid
    scores = np.minimum(c*y-a[:,0],-(b+c[:,None]*(x*h-y)).max(axis=1))
    idx = np.argmax(scores)
    if scores[idx] > 1.e-7 and c[idx] < hi[idx]:
        return round(float(eps[idx,0])*grid), round(float(c[idx])*grid)


def search(s,f):
    x = 1.
    for i in range(500):
        y = 1+i*dy
        H = 1-s*.4098*sqrt(y)
        end = face(x,y,0,1,H,f)
        if end and H>0:
            print(-1,*end)
            return
        H = 1-s*.4098*sqrt(y+dy)
        if H <= 0:
            raise ArithmeticError((s,f,"no heat"))
        lo,hi,trial = 0, min(40*10000,int(x/(2*dy)*10000)), (0,0)
        for _ in range(12):
            mid = (lo+hi)//2
            if not mid:
                break
            attempt = face(x,y,1,mid/10000,H,f)
            if attempt:
                lo,trial = mid,attempt
            else:
                hi = mid
        print(lo,*trial)
        x -= dy*lo/10000
    raise ArithmeticError("no terminal face")


if __name__ == "__main__":
    for s,f in [(2035,100),(2075,90),(2115,80),(2155,70),(2235,50),(2333,25),(2390,10)]:
        print("row",s,f)
        search(s/1000,f/100)
