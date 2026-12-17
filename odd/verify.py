"""Exact verification of the scalar bound, using integers only in substitutions."""
from fractions import Fraction as F
from math import comb


def add(*args):
    a = [0]*max(map(len,args))
    for p in args:
        for j,c in enumerate(p):
            a[j] += c
    return a


def mul(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def parts(r):
    # N/(1000 D) = f(rx).
    def power(t):
        return [comb(24,i)*24000**(24-i)*(r*t)**i for i in range(25)]
    p,q = power(23),power(231)
    d = mul(p,q)
    n = add(mul([14],d),mul([200*24000**24],q),mul([1074*24000**24],p))
    return n,d


def polynomial(cap):
    n,d = parts(1)
    g,h = parts(4)
    return add(mul([9500,2*cap-9500-6440],mul(n,h)),
               mul([0,-5],mul(n,g)),mul([-10**7],mul(d,h)))

def positive(p,l,h):
    # Transform by x=(l+h*t)/(4+4*t), endpoints specified in quarters.
    a=[p[-1]]
    for j in reversed(range(len(p)-1)):
        n=len(p)-1-j
        a=add(mul(a,[l,h]),[p[j]*4**n*comb(n,k) for k in range(n+1)])
    return min(a)>0


def check():
    p=polynomial(9503)
    ends=[0,2,3,4,8,16,32,64,128,256,512,1024]
    for l,h in zip(ends,ends[1:]):
        if not positive(p,l,h):
            raise ArithmeticError((l,h))
    # Tail x=256+t.
    a=[p[-1]]
    for v in p[-2::-1]:
        a=add(mul(a,[256,1]),[v])
    if min(a)<=0 or len(p)!=98:
        raise ArithmeticError("tail or degree")
    print("degree",len(p)-1,"positive coefficients on",len(ends)-1,"intervals and tail")
    gap=F(4098,10000)**2-F(185955292,10**9)*F(9503,10000)**2
    if gap<=0:
        raise ArithmeticError("cubic")
    print("strict squared margin",gap)
    # Actual countercheck, not just a failed sufficient test.
    bad=polynomial(9502)
    if sum(v*F(15,16)**j for j,v in enumerate(bad))>=0:
        raise ArithmeticError("negative control")
    print("0.9502 rejected at x=15/16 for this weight")


if __name__=="__main__":
    check()
