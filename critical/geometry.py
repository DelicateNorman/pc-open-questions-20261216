"""Independent exact geometry checks, including a collapsing residual fiber."""
from fractions import Fraction as F
from itertools import product
import sympy as sp

def check(N,x):
    n=N-len(x)
    c=F(N-sum(x),n)
    r2=sum(z*z for z in x)
    D=2*N-r2-n*c*c
    assert c>0 and D>=0 and D<n*(n-1)*c*c
    d=len(x)
    one=sp.ones(d,1)
    q=sp.Matrix(x)
    G=sp.eye(d)-(one*one.T+(q-one)*(q-one).T)/N
    assert G.det()==F(n*D,N**2)
    if D==0:
        assert G.rank()==d-1
        return
    # Least squared residual velocity satisfying mass and energy constraints:
    # distribute the mass shift equally, then move parallel to residual deviations.
    lift=sp.eye(d)+one*one.T/n+(q-c*one)*(q-c*one).T/D
    assert lift*G==sp.eye(d)
    if r2>0:
        u=D/(n*c*c)
        V=sp.Matrix([u*z*z/r2 for z in x])
        assert (V.T*lift*V)[0] <= (N/(n*c))**2*u

cases=0
for d in (1,2,3):
    for x in product((F(0),F(1,2),F(1),F(2),F(5,2)),repeat=d):
        check(61,x)
        cases+=1
for k in (2,3,8,17):
    N=k*k+1
    for a in (0,1,5,40,100):
        check(N,[1+k-F(1,10**a)])
        cases+=1
    check(N,[1+k])
    cases+=1
print('projection, least-norm lift, dual bound or rank at collapse:',cases)

# Differentiate the normalized and the unnormalized entropy expressions.
s,t,N,n=sp.symbols('s t N n', positive=True)
c=(N-s)/n
e=(2*N-t)/(n*c**2)
u=e-1
beta=sp.Symbol('beta')
eta=1-2*beta*e
# At the point in question the entropy has derivative beta. Replacing it
# by its tangent line leaves first derivatives unchanged.
E=n*(sp.log(c)+beta*e)
for a,target in ((s,-eta/c),(t,-beta/c**2)):
    diff=sp.diff(E,a)
    assert sp.simplify(diff-target)==0
# Gradient and divergence checks in more than one dimension.
for d in (1,2,4):
    x=sp.symbols('x:'+str(d),positive=True)
    rad=sum(z**2 for z in x)
    m=sum(z**3 for z in x)/rad
    div=sum(sp.diff(z**2/rad,z) for z in x)
    assert sp.simplify(div-2*(sum(x)-m)/rad)==0
    for z in x:
        partial=u.diff(s)+2*z*u.diff(t)
        assert sp.simplify(partial-2*(e/c-z/c**2)/n)==0
print('symbolic entropy derivatives, residual variance gradient and divergence matched')
