"""An alternative exact proof using the three Fourier determinants and a cubic."""
from sympy import Matrix, Rational as Q, symbols, eye, Poly

a, b = Q(53031, 100000), Q(309, 4000)
r = (2*b-1)*(a*a+a-1)/(2*(a-b))
q = (1-2*a)*(b*b+b-1)/(2*(a-b))
c, w = symbols("c w")
det = ((1+2*c*a)*(1-c)*(1+2*c*b)
       -4*(1-c**2)*((1+2*c*a)*q+(1+2*c*b)*r))
assert Poly(det,c).rem(Poly(4*c*c+2*c-1,c)).is_zero
assert Q(1,2) < a < Q(3,5) and 0 < b < Q(1,10) and min(q,r)>0
# The center entry of the Hermitian tridiagonal is the Schur complement pivot.
# Nontrivial roots of unity have -0.81 < cos < 0.31; outer entries are positive.
assert 1-2*Q(81,100)*a>0 and 1-2*Q(81,100)*b>0
assert 4*Q(-81,100)**2+2*Q(-81,100)-1>0 and 4*Q(31,100)**2+2*Q(31,100)-1>0
# For each nonconstant mode, evaluate the quadratic of its nonzero
# eigenvalues at L. Use a rational enclosing interval for each cosine.
u, v, z = 1+2*c*a, 1-c, 1+2*c*b
trace = u+v+z
sigma2 = u*v+v*z+u*z-4*(1-c*c)*(r+q)
L = 1+2*a
minimal = Poly(4*c*c+2*c-1,c)
for f in [2*L-trace, L**2-L*trace+sigma2]:
    linear = Poly(f,c).rem(minimal)
    assert all(linear.eval(t)>0 for t in [Q(-81,100),Q(31,100)])
print("rank two in all five Fourier modes; simple top eigenvalue", L, "excess", 2*a-1)
# Multiplication by diag(1,-1,1) on the left gives a real symmetric matrix.
M = Matrix([[a, r**Q(1,2), 0],
            [r**Q(1,2), Q(1,2), -q**Q(1,2)],
            [0, -q**Q(1,2), b]])
poly = Poly((w*eye(3)-M).det(), w)
roots = poly.intervals(eps=Q(1,10**18))
assert len(roots)==3
intervals = []
for (lo, hi), n in roots:
    assert n == 1 and lo*hi>0
    lower, upper = sorted([lo**2, hi**2])
    assert 0 < lower <= upper < 1
    intervals.append((lower*(1-upper), upper*(1-lower)))
lb, ub = (max(pair[i] for pair in intervals) for i in range(2))
assert ub < Q("0.056767112")
assert Q("1.06787183") < (2*a-1)/ub <= (2*a-1)/lb < Q("1.06787185")
print("Three roots isolated; 1.06787183 < ratio < 1.06787185")
