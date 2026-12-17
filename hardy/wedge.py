"""Independent occupation-basis check on nine sites and five fermions."""
from itertools import combinations, product
import sympy as s


def need(ok):
    if not ok:
        raise ArithmeticError("wedge identity failed")


# Use two generic reflections with a common denominator to keep minors integral.
v=s.Matrix([2,1,-3,0,7,-2,1,-4,3])
w=s.Matrix([1,-2,2,5,3,-1,0,6,2])
U=(v.dot(v)*s.eye(9)-2*v*v.T)*(w.dot(w)*s.eye(9)-2*w*w.T)
scale=v.dot(v)*w.dot(w)
need(U.T*U==scale**2*s.eye(9))
masks=list(product(range(2),repeat=2))
sites=list(combinations(range(9),5))
pairs=list(combinations(range(9),2))
occupied=[(2*a,2*a+1,4+2*b,5+2*b,8) for a,b in masks]
A=s.Matrix([[U.extract(row,col).det(method='bareiss') for col in occupied]
            for row in sites])/scale**5
need(A.T*A==s.eye(4))
K=lambda j:(j-3)**4
W=lambda j,k:s.Rational(1,(k-j)**4)
one=A.T*s.diag(*(sum(K(i) for i in row) for row in sites))*A
two=A.T*s.diag(*(sum(W(*ij) for ij in combinations(row,2)) for row in sites))*A
Y=s.diag(*(W(*ij) for ij in pairs))
def wedge(i,j):
    return s.Matrix([U[p,i]*U[q,j]-U[p,j]*U[q,i] for p,q in pairs])/scale**2
def overlap(i,j,k,l):
    return (wedge(i,j).T*Y*wedge(k,l))[0]
single=U.T*s.diag(*(K(i) for i in range(9)))*U/scale**2
cross=[overlap(k,k+1,k+2,k+3) for k in (0,4)]
need(all(c!=0 for c in cross))
for i,col in enumerate(occupied):
    for j in range(4):
        diff=[k for k in range(2) if masks[i][k]!=masks[j][k]]
        need(one[i,j]==(0 if diff else sum(single[k,k] for k in col)))
        if not diff:
            expected=sum(overlap(k,l,k,l) for k,l in combinations(col,2))
        elif len(diff)==1:
            expected=cross[diff[0]]
        else:
            expected=0
        need(two[i,j]==expected)
t=s.Symbol("t",real=True)
z=s.Matrix([1,t,t,t*t])
actual=(z.T*two*z)[0]
diag=sum(z[i]**2*two[i,i] for i in range(4))
off=2*t*(1+t*t)*sum(cross)
need(s.expand(actual-diag-off)==0 and off!=0)
for wrong in (-off,2*off,off/2,2*t*sum(cross)):
    need(s.expand(actual-diag-wrong)!=0)
print("126 site configurations, 4 determinants, all 16 matrix elements per operator checked")
print("sign, doubled, halved and missing spectator factors rejected")
