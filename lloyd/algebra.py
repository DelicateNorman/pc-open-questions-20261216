"""Check the implicit derivatives, log-square completion and change of pins."""
import sympy as m


def zero(x):
    if m.factor(x) != 0:
        raise ArithmeticError(x)


k,y = m.symbols("k y", positive=True)
ratio = y**2*(1-k)/(k**2*(1-y))
der = -m.diff(ratio,y)/m.diff(ratio,k)
zero(der-k*(1-k)*(2-y)/(y*(1-y)*(2-k)))
zero(m.diff(der,y)+m.diff(der,k)*der -
     2*k*(1-k)*(y-k)*(4-k-y)/(y**2*(1-y)**2*(2-k)**3))
z,w,b,c = m.symbols("z w b c")
zero((w+z*b*c)**2+(1-z*c**2)*(1+z*b**2)
     -(1+w**2+z*(b**2-c**2+2*b*c*w)))
e,t,q,f = m.symbols("e t q f",positive=True)
D = (e+t)**2+f**2
u = ((q+t)**2+f**2)/D-1
zero((q**2-e**2)/D-u*(1-2*t/(e+q+2*t)))
# v = J(s), y = sqrt(1+2st/k)-1
s = k*y*(y+2)/(2*t)
v = s+k*y
zero(1+2*t*v/(k*(1+t)**2)-(1+y/(1+t))**2)
zero(s-v*(1-2*t/(2*(1+t)+y)))
# In the tilt write s*t*q_i=(a_i^2-h^2)/(2h); expand the entire quadratic.
n = 4
G = m.Matrix(n,n,lambda i,j: m.Symbol("g%d%d"%(min(i,j),max(i,j))))
pins = m.Matrix(m.symbols('a:4'))
h = m.Symbol('h',positive=True)
old = h*m.ones(n,1)
tilt = pins.applyfunc(lambda x:(x*x-h*h)/(2*h))
zero(old.dot(G*old)/2+tilt.dot(G*old)-pins.dot(G*pins)/2-
     sum((pins[i]-pins[j])**2*G[i,j]/2 for i in range(n) for j in range(i)))
print("symbolic checks passed: 2 derivatives, log, 3 scalar identities, 4-site tilt")
