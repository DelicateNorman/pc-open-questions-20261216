"""Seeded finite-grid diagnostic in the unit disk. No scaling claim."""
from collections import deque
from math import sqrt, pi
import numpy as np
from verify import projected

R=10**6


def points(rng,n):
    z=[]
    while len(z)<n:
        a=rng.integers(-R,R+1,(2*(n-len(z))+10,2))
        z.extend(a[(a*a).sum(axis=1)<R*R])
    return np.array(z[:n])


def assignment(rng,n):
    z=points(rng,2*n+1)
    X,Y=z[:n+1],z[n+1:]
    _,E=projected(X,Y)
    start,end=[int(np.argmin(((X-[x,0])**2).sum(axis=1))) for x in [-R//2,R//2]]
    adj=[[] for x in X]
    for a,b in E:
        adj[a].append(b)
        adj[b].append(a)
    q=deque([(start,-1,0)])
    while q:
        i,p,k=q.popleft()
        if i==end:
            return k
        for j in adj[i]:
            if j!=p:
                q.append((j,i,k+1))
    raise ValueError("disconnected")


def loop_erased(rng,m):
    # Wilson from the left point to the right root. Omitting outside steps
    # by holding at the current vertex has no effect on loop erasure.
    walk=[(-m//2,0)]
    rank={walk[0]:0}
    directions=[(1,0),(-1,0),(0,1),(0,-1)]
    while True:
        for i in rng.integers(4,size=1024):
            dx,dy=directions[i]
            x=walk[-1][0]+dx
            y=walk[-1][1]+dy
            if (x,y)==(m//2,0):
                return len(walk)
            if x*x+y*y>=m*m:
                continue
            if (x,y) in rank:
                while walk[-1]!=(x,y):
                    del rank[walk.pop()]
            else:
                rank[(x,y)]=len(walk)
                walk.append((x,y))


def describe(a):
    return round(a.mean(),5),round(a.std(ddof=1)/sqrt(len(a)),5)


if __name__=="__main__":
    for n,trials in [(32,512),(64,384),(128,256),(256,128),(512,80),(1024,40)]:
        rng=np.random.default_rng(271828+n)
        m=2*round(sqrt(n/pi)/2)
        A=np.array([assignment(rng,n) for _ in range(trials)])
        B=np.array([loop_erased(rng,m) for _ in range(trials)])
        print("n, mesh denominator, runs",n,m,trials,"scaled mean, s.e.",
              describe(A*n**(-5/8)),describe(B*m**(-5/4)),flush=True)
