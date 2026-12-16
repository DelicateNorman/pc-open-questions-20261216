"""Upper bound for the real vortex index, Python 3.12, no external packages.
All rounding for the finite and infinite ranges is by integer or rational arithmetic.
Run without -O. See bound.md for the analytic argument."""
from fractions import Fraction as Q
from math import comb, isqrt

S = 10**9
START, END = S//5, 11*S//5
PI_LO = Q(157,50)

def up(a,b):
    return -((-a)//b)

def sqrt_up(a):
    return isqrt(a-1)+1 if a else 0

def polynomial():
    # Coefficients of 25 P(z), in ascending order.
    a = [395,-33,-1550,-734,2315,1575,-1500,0,600,0,-100]
    for l,r in [(Q(0),Q(1,2)),(Q(1,2),Q(3,4))]:
        # (1+u)^10 * P((l+r*u)/(1+u)).
        c=[Q(0)]*11
        for i,ai in enumerate(a):
            for j in range(i+1):
                for k in range(11-i):
                    c[j+k]+=Q(ai,25)*comb(i,j)*comb(10-i,k)*l**(i-j)*r**j
        assert min(c)>0
        print('polynomial',l,r,'smallest coefficient',min(c))

def cost_bounds(n,m,Y):
    # Y=S*y; upper enclosures in units 1/S for minus the lower,
    # then minus the upper eigenvalue. First increase e (Loewner).
    E=up(S*S,25*Y)
    F=Y-E
    assert F>=0
    d=(n*F)**2+(2*m*S)**2
    a=E-F-(m*m*S//(n*n))
    return a+up(sqrt_up(d),n), a-isqrt(d)//n

def advance(n,Z,Y):
    # Round down a log increment for 1+y, then a lower Taylor bound.
    T=628*S*S//(100*n*sqrt_up(Z*S))
    term=growth=S
    for i in range(1,6):
        term=term*T//(i*S)
        growth+=term
    R=min(END,(S+Y)*growth//S-S)
    assert R>Y
    return R

def steps(n,m):
    Y=START
    while True:
        Z,W=cost_bounds(n,m,Y)
        count=int(Z>0)+int(W>0)
        if not count or Y==END:
            yield Y,None,count
            return
        R=advance(n,Z,Y)
        yield Y,R,count
        Y=R

def core(n,m):
    return sum(5*j*j<6*n*n for j in (n-m,n+m))

def finite():
    assert 64**2>=4*10**3
    least=None
    intervals=0
    for n in range(64,320):
        cost=0
        for m in range(1,2*n):
            cost+=core(n,m)
            for _,R,c in steps(n,m):
                cost+=c
                intervals+=int(R is not None)
        bound=Q(3*n*n,5)+2*cost
        gap=n*(n-1)-bound
        assert gap>0,(n,bound)
        if least is None or gap<least[0]:
            least=gap,n
        if n in (64,65,100,128,200,319):
            print('n',n,'one-copy cost',cost,'bound',bound,'gap',gap)
    print('intervals',intervals,'smallest gap and degree',least)

def infinite():
    b=Q(1,28)
    c=2*b
    r=Q(1,320)  # upper bound on 1/n
    assert b**3>=4*r*r
    # Evaluate bound/n^2 + 1/n. Disk, boundary traces, exterior.
    total=(1+c)/2+r+2*(2+c/2)*r+4*r
    for j in range(6):
        y=c+Q(j,3)
        e=4*b*b/y
        F=y-e
        v=1/(3*(1+y))
        h=(v-v*v/2+v**3/3)/2
        for i in range(56):
            l,u=Q(i,28),Q(i+1,28)
            d=F*F+4*u*u
            R=Q(sqrt_up(up(d.numerator*S*S,d.denominator)),S)
            d=F*F+4*l*l
            L=Q(isqrt(d.numerator*S*S//d.denominator),S)
            for z in (e-F-l*l+R,e-F-l*l-L):
                if z>0:
                    w=Q(sqrt_up(up(z.numerator*S*S,z.denominator)),S)
                    total+=2*(Q(1,28)+r)*(r+h*w/PI_LO)
    assert total<Q(987,1000)
    print('infinite range bound including 1/n, rounded up to millionths:',
          up(10**6*total.numerator,total.denominator))

if __name__=='__main__':
    polynomial()
    finite()
    infinite()
