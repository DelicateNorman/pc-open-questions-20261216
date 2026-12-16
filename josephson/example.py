"""Exact Matsubara enclosure of an attainable quartic coefficient at beta=pi."""
from fractions import Fraction as Q

# Signed normal couplings and positive contact weights, in hundredths.
E=(1100,-4363,10619,-21886,40902,-71337,117805,-183667,
   277282,-385888,481043,-623102)
W=(1514,2842,5331,9296,15268,23793,35268,47056,58382,63097,37922,7045)


def sample(r):
    a=c=0
    d=1
    for e,w in zip(E,W):
        f=(100*r)**2+e*e
        a,c,d=a*f+d*w*(100*r),c*f+d*w*e,d*f
    return 4*(c*d)**2, (d*d+a*a+c*c)**2


def bound(n):
    scale=10**23
    s=t=0
    for r in range(1,2*n,2):
        p,q=sample(r)
        if not 0<=p<=q:
            raise ArithmeticError("nonphysical value")
        s+=scale*p//q
        t+=scale*p*p//(q*q)
    R=2*n+1
    b=abs(sum(Q(w*e,100**2) for w,e in zip(W,E)))
    b+=abs(sum(Q(w*e**3,100**4) for w,e in zip(W,E)))/R**2
    b+=sum(Q(w*abs(e)**5,100**6) for w,e in zip(W,E))/R**4
    tail=4*b*b*(Q(1,R**4)+Q(1,6*R**3))
    a0,a1=Q(s,scale),Q(s+n,scale)+tail
    b0,b1=Q(t,scale),Q(t+n,scale)+tail
    return 3*b0/(2*a1)-1,3*b1/(2*a0)-1,tail


if __name__=="__main__":
    lo,hi,tail=bound(65536)
    if not Q('0.02063885')<lo<=hi<Q('0.02063886'):
        raise ArithmeticError("claimed interval not proved")
    print("alpha_r strictly between 0.02063885 and 0.02063886")
    print("first-moment tail upper bound (rounded):",float(tail))
