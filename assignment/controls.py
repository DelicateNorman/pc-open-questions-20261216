"""Exact finite controls on rational samples; no inference of universality."""
from random import Random
from fractions import Fraction as Q
from verify import certify,costs,projected,exhaustive,check
from geometry import check_cells


def reject(f,*args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError("bad certificate passed")


def run():
    rng=Random(3839)
    scale=982451
    count=geom=0
    for n in range(1,8):
        for trial in range(6):
            X,Y=[[(rng.randrange(1,scale),rng.randrange(1,scale)) for _ in range(m)]
                 for m in [n+1,n]]
            h,t=projected(X,Y)
            d,s=exhaustive(X,Y)
            check(h.tolist()==d and t==s)
            count+=1
            if n<=5:
                xp=[tuple(Q(a,scale) for a in p) for p in X]
                hp=[Q(a,scale**2) for a in d]
                prob=check_cells(xp,hp,s)
                check(0<prob<=1)
                geom+=1
    print("all deletions and permutations:",count,
          "clipped geometry, normalized tree law and coarea:",geom)

    X=[(0,0),(10,0),(0,10)]
    Y=[(8,2),(2,7)]
    w=costs(X,Y)
    h,t=projected(X,Y)
    reject(certify,w,h+1,t)
    reject(certify,w,[0,81,70],t)
    reject(certify,w,h,t[::-1])
    reject(certify,w,h,[(0,1),(0,1)])
    reject(certify,w,h,[(0,1),(1,2)])
    reject(projected,X,[Y[0],Y[0]])
    reject(projected,[X[0],X[1],X[1]],Y)
    reject(projected,X,[(1,2),(1,3)])  # ties after deleting site C
    reject(projected,X,[(0.5,1),(1,2)])
    # Each adjusted column has two minima, but the same pair twice.
    reject(certify,costs(X,[(1,2),(1,3)]),[0,10,50],[(0,1),(0,1)])
    print("10 invalid cases rejected")


if __name__=="__main__":
    run()
