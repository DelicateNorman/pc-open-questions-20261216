"""Calibration checks for the incompressible free-edge quotient, not an optimizer.
Run with assertions enabled, Python 3.12, SymPy 1.14 and mpmath 1.3.
"""
import sympy as s
import mpmath as m

# Du = [[a,b],[c,d]], t=lambda^2. Remove the tangential divergence.
a,b,c,d,t=s.symbols('a b c d t')
jac=a*d-b*c
A=a*a+b*b
B=2*jac-c*c-d*d
energy=t*((1+a)**2+b*b-1)+(c*c+(1+d)**2-1)/t
assert s.expand(t*energy-(t*t*A-B)
                -2*(t*t-1)*a-2*(a+d+jac))==0
assert s.expand(A-B-(a-d)**2-(b+c)**2)==0
print('finite energy, determinant constraint and rigidity identities: exact')

# f = exp(y)-h exp(y/t), y<=0. M(k) is integral of f^(k) squared.
h=(1+t**2)/2
def M(k):
    return s.Rational(1,2)-2*h*t**(1-k)/(1+t)+h**2*t**(1-2*k)/2
A0=M(1)+M(2)
B0=-2*(1-h)*(1-h/t)-M(0)-M(1)
cubic=t**3+t**2+3*t-1
assert s.cancel(B0-t**2*A0+(1-t)**2*(1+t)*cubic/(4*t))==0
p,q=s.Rational(543689,10**6),s.Rational(543690,10**6)
assert cubic.subs(t,p**2)<0<cubic.subs(t,q**2)
print('twice the mean gap B-lambda^4 A:',s.factor(B0-t**2*A0))
print('certified bracket for the infinitesimal test root:',p,q)

# Independent integration: form the two gradient rows before averaging,
# with no integration by parts and no use of the boundary trace formula.
m.mp.dps=68
def direct(stretch):
    z=m.mpf(stretch)**2
    alpha=(1+z*z)/2
    def at(j,y):
        angle=(2*j+1)*m.pi/8
        C,S=m.cos(angle),m.sin(angle)
        first=m.exp(y)
        second=alpha*m.exp(y/z)
        f=first-second
        fp=first-second/z
        fpp=first-second/z**2
        a,b,c,d=C*fp,S*fpp,S*f,-C*fp
        return 2*(a*d-b*c)-(c*c+d*d)-z*z*(a*a+b*b)
    # Sampling the four angles integrates these quadratic harmonics exactly.
    return m.quad(lambda y:sum(at(j,y) for j in range(4))/2,[-m.inf,-1,0])

for x in ['0.50','0.543689','0.543690','0.640','0.666','0.90']:
    u=s.Rational(x)**2
    algebra=(B0-t**2*A0).subs(t,u)
    quad=direct(x)
    assert abs(quad-m.mpf(int(algebra.p))/int(algebra.q))<m.mpf('1e-56')
    print(x,'direct mean gap times two',m.nstr(quad,12))
print('0.640 and 0.666 are not destabilized by this infinitesimal test')
