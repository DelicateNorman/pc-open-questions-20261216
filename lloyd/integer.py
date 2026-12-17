"""Independent integer enclosures for the fixed band. No external dependencies."""
from fractions import Fraction as F
from math import factorial, isqrt


def up(a, b):
    return (a+b-1)//b


def require(b):
    if not b:
        raise ArithmeticError("certificate failed")


P = 10**12
L = F(314159,100000)
H = F(314160,100000)
mu = 726750000000   # lower bound for 2-4/pi
lo = 1128370000000  # bounds for 2/sqrt(pi)
hi = 1128390000000


def constants():
    def at(q,n):
        return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
    require(L < 16*at(5,8)-4*at(239,9))
    require(H > 16*at(5,9)-4*at(239,8))
    require(F(mu,P) < 2-4/L)
    require(F(lo,P)**2 < 4/H and 4/L < F(hi,P)**2)


def gaussian(j, m):
    # exp(-(j/m)^2), lower via 1-x, upper via 1/(1+x)
    b = m*m*(1 << 24)
    l = P*(b-j*j)//b
    h = up(P*b,b+j*j)
    for _ in range(24):
        l = l*l//P
        h = up(h*h,P)
    return l,h


def normal(m):
    grid = [gaussian(j,m) for j in range(4*m+1)]
    # Prove r_* < 61/500 by a right-endpoint lower sum.
    val = 0
    for j in range(1,4*m+1):
        root = isqrt(P*P*(61*m*m+500*j*j)//(61*m*m))+1
        val += grid[j][0]*(2*P*P//(P+root))
    require(F(val*lo,P**3*m) > 2-4/H)
    # Normal tail beyond four, by integrating x/4 times the density.
    require(F(hi*grid[-1][1],8*P*P)*2 < F(1,1000000))
    return [x[1] for x in grid[:-1]]


def field(a, m, g):
    # Lower endpoint a/64. 1/sqrt(1-chi(v)/2) = sqrt(1+1/sqrt(1+v)).
    den = 8*64**2*61*m*m
    num = (4*64**2+a*a)*500
    val = 0
    for j,gj in enumerate(g):
        root = isqrt(P*P*(den+num*j*j)//den)
        val += gj*(1+isqrt(P*P+P**3//root))
    return up(val*hi,P*P*m)+P//1000000


def cos2(j,n):
    x = L*j/(2*n)
    z = sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(7))
    return up(P*z.numerator**2,z.denominator**2)


def anderson(a, c):
    # Upper endpoint (a+1)/64 for D; lower endpoint a/64 for the numerator.
    k = (a+1)**2
    val = 0
    for v in c:
        d = 4*P+up((4*64**2+k)*k*v,64**4)
        ratio = P+a*a*P**2//(64**2*d)
        loss = mu*P//(1+isqrt(d*P))
        val += isqrt(ratio*P**2//(P-loss))
    return val//len(c)


if __name__ == "__main__":
    constants()
    m,n = 2048,512
    g = normal(m)
    c = [cos2(j,n) for j in range(n)]
    gap = min(anderson(a,c)-field(a,m,g) for a in range(96,192))
    require(100*gap > P)
    print("r_* < 61/500; 96 pieces, gap at least", F(gap,P))
