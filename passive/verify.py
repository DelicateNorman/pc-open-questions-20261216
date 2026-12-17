"""Check rational parameters for the sixth-order separation certificate."""
from math import factorial
from fractions import Fraction
from sys import argv
import sympy as s


def need(b,msg):
    if not b:
        raise ValueError(msg)


x,r,h,v=s.symbols("x r h v")
w=1-x*x


def parameters():
    p=s.S.One
    L=1
    for k in range(8):
        if k in (6,7):
            if k==6:
                need(p.subs(x,1)==64,"endpoint sign")
            L+=2*6**k*factorial(2*k)*sum(abs(int(a)) for a in s.Poly(p,x).all_coeffs())
        p=s.expand(w*w*p.diff(x)+(4*k*x*w-2*x)*p)
    return L,Fraction(1,100*L*L)


def kernels():
    result=[]
    for k in range(5):
        expr=(1+r*(1+v))**k*(1+h*(-2*v+r*(1-v*v))/4)
        result.append(s.expand(r*s.integrate(expr,(v,-1,1))/2))
    return result


def verify(L,eps,polys):
    L,eps=Fraction(L),Fraction(eps)
    need(L>=parameters()[0],"derivative bound")
    need(eps>0 and 3*eps*L<2,"positivity and escape")
    need(len(polys)==5,"kernel count")
    for k,T in enumerate(polys):
        need(s.expand(T.diff(r,6)/factorial(k)-(0 if k<4 else 80*h/7))==0,
             "kernel derivative")
    margin=Fraction(80,7*54)-3*eps**2*L**3/8
    need(margin>0,"linear term may cancel")
    return margin


if __name__=="__main__":
    if len(argv) not in (1,3):
        raise SystemExit("usage: verify.py [L EPSILON]")
    try:
        L,eps=parameters() if len(argv)==1 else tuple(map(Fraction,argv[1:]))
        P=kernels()
        gap=verify(L,eps,P)
    except (ValueError,ZeroDivisionError) as e:
        raise SystemExit(str(e))
    print("L, epsilon:",L,eps)
    print("sixth derivatives divided by k!:",[T.diff(r,6)/factorial(k) for k,T in enumerate(P)])
    print("separation after division by 2 epsilon A(0) exceeds:",gap)
