"""Rational Slater energy of neutral Li in Hartree units."""
import sympy as s

r=s.Symbol('r')
a,b=s.Rational(8,3),s.Rational(2,3)
g=1-(a+b)*r/3


def moment(p,c):
    return sum(v*s.factorial(i)/c**(i+1) for (i,),v in s.Poly(p,r).terms())


def sector(m,n,c,d):
    # r>s: expand r^m in powers of r-s and s.
    return sum(s.binomial(m,k)*s.factorial(k)*s.factorial(m+n-k)/
               (c**(1+k)*(c+d)**(m+n-k+1)) for k in range(m+1))


def coul(p,q,c,d):
    return sum(u*v*(sector(i+1,j+2,c,d)+sector(j+1,i+2,d,c))
               for (i,),u in s.Poly(p,r).terms() for (j,),v in s.Poly(q,r).terms())


def need(ok):
    if not ok:
        raise ArithmeticError("neutral certificate failed")


if __name__=="__main__":
    n=moment(r*r,2*a)
    m=moment(r*r*g*g,2*b)
    need(n>0 and m>0 and moment(g*r*r,a+b)==0)
    valence=moment((g.diff(r)-b*g)**2*r*r/2-3*g*g*r,2*b)/m
    core=coul(1,1,2*a,2*a)/n**2
    need(core==5*a/8)
    J=coul(1,g**2,2*a,2*b)/(n*m)
    K=coul(g,g,a+b,a+b)/(n*m)
    E=a*a-6*a+core+valence+2*J-K
    print("core repulsion, valence energy, direct, exchange, total:",core,valence,J,K,E)
    need(E<-s.Rational(7405,1000))
    print("neutral energy < -7.405")
