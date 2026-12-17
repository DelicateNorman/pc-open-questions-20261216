"""Check the differential identities and every possible tie comparison."""
from itertools import combinations,product
import sympy as s

a,z,alpha=s.symbols("a z alpha", nonzero=True)
E=alpha*(a+1/a)
Delta=alpha*(a-1/a)
V=E-alpha*(z+1/z)
J=(z-a)/(a*z-1)

def zero(expr):
    if s.cancel(expr)!=0:
        raise ArithmeticError(expr)

zero(J*J.subs(z,1/z)-1)
zero(J+1/J-E/alpha+Delta**2/(alpha*V))
zero(-1/(s.I*z*V) - (-s.I/Delta)*s.diff(J,z)/J)
zero(J.subs(z,1)+1)
zero(J.subs(z,-1)-1)
# The two nonreal circle intersections can occur in either order.
def histories(ends,first):
    m=len(ends)
    for word in product("DR",repeat=m+1):
        if "RR" in "".join(word):continue
        signs=[first*(-1)**i*(1 if d=="D" else -1) for i,d in enumerate(word)]
        options=[ends[k] if word[k]==word[k+1]=="D" else [0] for k in range(m)]
        for choice in product(*options):
            turns=[0,0]  # exponents of J(+1) and J(-1)
            for k,t in enumerate(choice):
                power=2*signs[k] if t else 0
                assert signs[k]-signs[k+1]==power
                if t:turns[int(t<0)]+=power
            yield (signs[0],signs[-1]),turns

cases=same=0
for chart in [([1,-1],),([1],),([-1],),([],),([1],[-1]),([-1],[1])]:
    for initial in (1,-1):
        for (left,A),(right,B) in combinations(histories(chart,initial),2):
            cases+=1
            if left==right:
                same+=1
                assert abs(A[0]-B[0])==abs(A[1]-B[1])==2
print("5 symbolic identities;", cases,"comparisons;",same,"need the half-difference")
