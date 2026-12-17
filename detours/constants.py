"""Rational ceilings for the finite-size proof, independent of grid enumeration."""
from fractions import Fraction as F
from math import factorial

# Inputs to the proof. x = m h >= X, h = sqrt(q) <= H.
H = F(1,10**9)
delta = F(1,10**8)
X = 1000
assert delta/H >= 10
# Floor and ceiling estimates, at their worst endpoints.
assert 1/(1+H)-F(1,X) >= F(99,100)
assert (F(1,6)-F(1,X))/2 >= F(1,13)
# e bounded by a partial sum and a geometric tail.
lo = sum(F(1,factorial(i)) for i in range(5))
hi = lo+F(1,factorial(5))*F(6,5)
assert lo>F(5,2) and hi<3 and hi**2<10
margin = F(99,100)*F(3,5)-F(1,2)
assert margin>F(9,100)
assert 1/(4*F(9,100)**2*X)<F(1,4)
# 1-exp(-z) >= z/(1+z) >= z/2 for z=h/8 in [0,1].
assert H/8<=1
any_weight = 2*16**2
short_weight = 4*5*16*delta
assert short_weight<any_weight
assert 4*any_weight*short_weight < F(1,10)**2
# Geometric series starts at ceil(x/6) - 1, and 10>e^2.
assert 8*10*F(10,9)<90
assert F(2,6)-F(1,4)==F(1,12)
assert X>24 and F(90*X**2,2**(X//12)) < F(1,4)
# At least L/2 choices in each of the five falling factors.
assert delta/H >= 8
C = delta**5 / (2*26*2**5*2**5*factorial(4))
assert C==delta**5 / (52*32*768)
print("Joint failure bound < 1/2; lower coefficient",C)
