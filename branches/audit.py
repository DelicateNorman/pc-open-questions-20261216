"""Exact checks of the two independent limits and the fixed phase, beyond samples of S3."""
import sympy as S
from itertools import product
s,t,u,v,z,L,a,b,c,e=S.symbols('s t u v z L a b c e')
def f(x):return x/(x*x-1)
def old(x):return -x/(x*x+1)
def phase(B,x,y):
    h=lambda p:B.subs(z,1+p)
    return h(x+y)*h(-x)*h(-y)+h(-x-y)*h(x)*h(y)
B=z**3-z
def zero(x):
    assert S.cancel(x)==0
zero(phase(B,s,t)+6*s**2*t**2*(s+t)**2*(s*s+s*t+t*t-3))
zero(f(-1/s)-f(s))
zero(old(1/s)-old(s))
for m in range(3,18,2):
    # Simultaneous leading by a polynomial in one small variable.
    w=lambda x:(x+e)**m+a*e**2*(x+e)**(m-2)
    U=w(s+t)*w(-s)*w(-t)+w(-s-t)*w(s)*w(t)
    zero(U.subs(e,0))
    zero(S.diff(U,e).subs(e,0)+2*m*(s*t*(s+t))**(m-1)*(s*s+s*t+t*t))
print('simultaneous leading terms: odd b from 3 to 17')
# Check the sign pattern from the original 8-sign sum in a non-solution.
# Finite 3rd point r(1+e), for which e*y(1+e) -> 1/2.
for m in [3,5,7]:
    P=lambda x,y:(x+(1-x*x)*y)*(x**(m-2)*y**2+3*x+y)
    B=z**(m-2)*(1-z*z)
    for x,y in [(S.Integer(2),S.Integer(4)),(S.Integer(-5),S.Integer(3))]:
        A=P(x+y,f(x)+f(y));D=P(x-y,f(x)-f(y))
        z3=1+e
        R=0
        for j,k,l in product([-1,1],repeat=3):
            R+=P(j*x+k*y+l*z3,j*f(x)+k*f(y)+l*f(z3))*P(j*x-k*y,j*f(x)-k*f(y))*P(j*x-l*z3,j*f(x)-l*f(z3))*P(k*y-l*z3,k*f(y)-l*f(z3))
        zero(S.cancel(R/(2*f(z3)**9)).subs(e,0)-A*phase(B,x,-y)-D*phase(B,x,y))
print('six nontrivial vertical reductions checked')
W=lambda x,y:x+(1+x*x)*y
K=lambda x,y:a*x+b*y*(x*y+2)
P=lambda x,y:W(x,y)*K(x,y)
ym=old(s)-old(t)
yp=old(s)+old(t)
zero((s+t)*K(s-t,ym)-(s-t)*K(s+t,yp))
zero(P(s-t,ym)*(s+t)**2*(s*s+s*t+t*t+3)+P(s+t,yp)*(s-t)**2*(s*s-s*t+t*t+3))
# Direct phase verification at a primitive sixth root, via quotient by w^2-w+1.
w=S.symbols('w')
def E(x,y,m):return ((x-y)/(x+y))**(m-1)*(x*x-x*y+y*y)/(x*x+x*y+y*y)
for m in [3,5,7,9]:
    H=E(w,3,m)-E(S.Integer(1),3,m)*E(w-1,3,m)
    assert not H.has(S.Float)
    n,d=S.fraction(S.cancel(H))
    assert S.rem(d,w*w-w+1,w)!=0
    assert (S.rem(n,w*w-w+1,w)==0)==(m==3)
print('known pair phase symbolic; direct fusion passes for 3, rejects 5,7,9')
