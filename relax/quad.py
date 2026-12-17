"""Rebuild the quadrilateral equalities without importing verify.py."""
import sympy as s

if not __debug__:
    raise RuntimeError("Run without -O")

r,u,v,x = s.symbols("r u v x")
Q = s.Rational
B = s.Matrix([[Q(5,11),-Q(2,11)],[-Q(1,3),Q(1,6)]])
c = s.ones(2,1)
P = [(-3,-2),(2,-2),(4,2),(-1,3)]
ends = [tuple(B*s.Matrix(p)+c) for p in P]
print("face endpoints",ends)
I = sorted(a for a,b in ends if b==0)
J = sorted(b for a,b in ends if a==0)
assert I==[Q(25,11),Q(27,11)] and J==[Q(5,3),Q(11,6)]
a,b = B*s.Matrix([u,v])+c
assert s.expand(66*(1-a*b)-10*u**2-2*v**2+9*u*v+8*u-v)==0
assert c*c.T+Q(11,2)*B*B.T==s.diag(Q(51,22),Q(127,72))

M = B*s.diag(1,r)*B.inv()
forces = [M*(s.Matrix(z)-c) for z in [(x,0),(0,x)]]
for i,(l,h) in enumerate((I,J)):
    num = forces[i][i]
    den = -x*forces[i][1-i]
    N = s.cancel(s.diff(num,x)*den-num*s.diff(den,x))
    print("derivative checks on line",i+1)
    assert s.degree(N,x)==2
    for y in (l,h):
        e = s.expand(33*N.subs(x,y))
        print(" endpoint x",y,"=>",e)
        assert s.diff(e,r,2)<0 and min(e.subs(r,a) for a in (1,4))>0
    assert s.simplify(s.diff(N,x,2)+
           (22*(r-1)*(4*r-5)/3 if i==0 else 120*(r-1)*(5*r-4)/11))==0
    if i==0:
        assert s.simplify(s.diff(N,x).subs(x,l)-4*(r-1)*(2*r+5)/3)==0
        assert s.simplify((-forces[0][1]).subs(x,h)-(4-r)/3)==0

t0, = s.solve(forces[1][0],x)
assert s.factor(t0-(104*r-115)/(60*(r-1)))==0
assert s.factor(forces[1][1].subs(x,t0)+11*r/(60*(r-1)))==0
assert t0.subs(r,Q(15,4))==J[0] and s.limit(t0,r,s.oo)<Q(127,72)
mass = lambda a,b,w: (a+b-w)/(a*b)
ordinary = mass(*I,Q(51,22))+mass(*J,Q(127,72))-1
cut = s.factor(mass(*I,Q(51,22))+mass(t0,J[1],Q(127,72))-1)
threshold, = s.solve(cut,r)
print("excesses",ordinary,cut,"threshold",threshold)
assert threshold==Q(455,118) and ordinary==Q(1,29700)
assert Q(22,51)+Q(72,127)<1
p = []
for l,h,V in [(*I,Q(51,22)),(t0.subs(r,threshold),J[1],Q(127,72))]:
    p.extend(s.Matrix([[l,h],[l*l,h*h]]).inv()*s.Matrix([1,V]))
print("masses (both lines increasing)",p)
assert p==[Q(33,100),Q(11,108),Q(113569,448200),Q(209,664)]
assert sum(p)==1
