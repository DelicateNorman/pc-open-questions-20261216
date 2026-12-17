"""Check the flat-layer formula in Cartesian coordinates by differentiating."""
import sympy as s

x,y,z,t,w=s.symbols("x y z t w",positive=True)
X=(x,y,z)
r2=x*x+y*y+z*z
gap=s.Rational(9,16)-r2
logH=-1/gap-8*z**(-s.Rational(1,3))
actual=sum(logH.diff(i,2)+logH.diff(i)**2 for i in X)
expr=4*r2/w**4-8*r2/w**3-6/w**2+(64*t**8-32*t**7)/9-32*t/(3*w**2)
sub={w:gap,t:z**(-s.Rational(1,3))}
if s.cancel(actual-expr.subs(sub))!=0:
    raise ArithmeticError("Cartesian derivative failed")
if s.cancel(actual-expr.subs(sub)-64*z**(-s.Rational(1,3))/(3*gap**2))==0:
    raise ArithmeticError("wrong cross sign")
lo=(4-s.Rational(8,16))/2-s.Rational(6,256)
small=s.Rational(32,9)*t**8*w**4-s.Rational(32,3)*t*w**2
sq=s.Rational(32,9)*(t**4*w**2-s.Rational(3,2)*t**(-3))**2
if s.cancel(small-sq+8*t**(-6))!=0:
    raise ArithmeticError("square identity")
if not (lo>s.Rational(3,2) and lo-s.Rational(64,3*256)>1 and lo-s.Rational(8,16)>1):
    raise ArithmeticError("rational lower bounds")
print("Laplacian and square identities passed; lower constants:",lo-s.Rational(64,3*256),lo-s.Rational(8,16))
