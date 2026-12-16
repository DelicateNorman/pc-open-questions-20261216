"""Continuous scalar certificate, using only integers and fractions.

Checks both the maximum and the derivative condition of the modified
Matsubara comparison, including the infinite tail. See comparison.md.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb

C = Q(3619,5000)
SCALE = 10**14
END = 701
TESTS = ((7,13,Q(7,10),Q(7,10),Q(8,10000)),
         (9,17,Q(1,2),Q(1,4),Q(1,4000)))


def require(b, why):
    if not b:
        raise ArithmeticError(why)


def calibration(u,v,k,l,cap):
    x,y = Q(u-1,u+1), Q(v-1,v+1)
    rho=(y-x)/(1-x*y)
    p=y*(1-x*x)/rho
    q=x*(1-y*y)/rho
    return x*y, 1/(p*p/k+q*q/l), cap


def deriv(f):
    return [i*a for i,a in enumerate(f) if i]


def logder(f):
    p=deriv(f)
    return [a-b for a,b in zip(p+[0,0],[0,0]+p)]


def supnorm(f):
    n=len(f)-1
    return max(abs(sum(Q(comb(i,j),comb(n,j))*f[j]
                       for j in range(i+1))) for i in range(n+1))


def atan_small(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))

def global_bounds():
    # Bound second derivatives on an odd cell, and variation of first
    # derivatives in the midpoint estimate. See comparison.md.
    h=[0,0,-C,0,1]
    for f,K in ((h,4),(logder(h),16)):
        d=logder(f)
        require(supnorm([v-w for v,w in zip(logder(d),d+[0])])<K,
                'chord bound')
        require(5*supnorm(deriv(f))+2*supnorm(deriv(deriv(f)))<144,
                'midpoint variation')
    pi_lo=16*atan_small(Q(1,5),8)-4*atan_small(Q(1,239),3)
    integral=Q(9143,7500)-Q(3881,10000)*pi_lo
    require(C==Q(3619,5000) and integral < -Q(1,5500),'integral')
    require(-Q(END,11000)+Q(144,4*END)+2*sum(t[-1] for t in TESTS)<0,
            'infinite tail')
    require(2*Q(END*END-1,END*END+1)**2>C,'r=1 sign')
    nodes=set()
    for u,v,k,l,cap in TESTS:
        for r,w in ((u,k),(v,l)):
            require(3<=r<END and r%2==1 and r not in nodes,'price node')
            nodes.add(r)
            require(0<w and 0<2*cap/w<C-w,'derivative sign')
            require(w*Q(END*END-r*r,END*END+r*r)**2>cap,'saturation')


def ceil(n,d):
    return -((-n)//d)

@lru_cache(maxsize=2048)
def endpoints(a):
    # Base (F,G), rounded upward separately at each summand.
    x,y=a.numerator**2,a.denominator**2
    F=G=0
    for r in range(1,int(a)+1,2):
        N=x-r*r*y
        D=x+r*r*y
        F+=ceil(SCALE*N*N*(5000*N*N-3619*D*D),5000*D**4)
        if r>1:
            G+=ceil(SCALE*2*N*(D*D-N*N)*(10000*N*N-3619*D*D),
                    5000*D**5)
    return Q(F,SCALE),Q(G,SCALE)


def u(a,r):
    return max(Q(0),(a*a-r*r)/(a*a+r*r))

def upper(a,b,n,params):
    f0,g0=endpoints(a)
    f1,g1=endpoints(b)
    h=n*(b-a)**2/(8*a*a)
    F=max(f0,f1)+4*h
    G=max(g0,g1)+16*h
    for (i,j,k,l,cap),(s,L,_) in params:
        # Subtract the head penalty at the left, add tail prices on
        # the right, and include both derivative limits at each cap.
        F-=min(cap,L*max(Q(0),(a-1)/(a+1)-s)**2)
        for r,w in ((i,k),(j,l)):
            if b<=r:
                continue
            ub=u(b,r)
            F+=min(cap,w*ub**2)
            if w*u(a,r)**2<=cap:
                G+=2*w*ub
    return F,G


def cells():
    params=[(p,calibration(*p)) for p in TESTS]
    for left in range(3,END,2):
        n=(left+1)//2
        stack=[(Q(left),Q(left+2),0)]
        while stack:
            a,b,d=stack.pop()
            f,g=upper(a,b,n,params)
            if f<0 and (b<=6 or g<0):
                yield a,b,d,f,None if b<=6 else g
                continue
            require(d<26,f"unresolved [{a},{b}]")
            mid=(a+b)/2
            stack.extend(((mid,b,d+1),(a,mid,d+1)))


def main():
    global_bounds()
    require(Q(16,25)<C and 2*Q(9,25)<=C, "short cells")
    cur=Q(3)
    F=G=-1
    depth=count=0
    for a,b,d,f,g in cells():
        require(cur==a<b,'coverage')
        cur=b
        count+=1
        depth=max(depth,d)
        F=max(F,f)
        if g is not None:
            G=max(G,g)
    require(cur==END,'missing cell')
    print("Intervals",count,"max depth",depth)
    print("Largest F and G bounds (rounded)",float(F),float(G))
    print("Certified moment and quartic bounds",C,3*C/2-1)


if __name__=="__main__":
    main()
