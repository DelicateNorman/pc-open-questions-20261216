"""Independent rational proof for the fixed parameters of example.json only."""
from fractions import Fraction as F
from math import factorial as fact, isqrt


def up(x):
    d = 10**14
    return F(1+isqrt(int(d*d*x)),d)


if not __debug__:
    raise RuntimeError("enable assertions")

# Classical rational bounds for pi, and log 2 < 7/10 by exp series.
lo,hi = F(333,106),F(355,113)
assert sum(F(7,10)**i/fact(i) for i in range(5)) > 2
# Coefficients of the product of three independent axis series.
axis = [F(1,fact(i)**2) for i in range(65)]
a = [F(1)]+[F(0)]*64
for _ in range(3):
    a = [sum(a[j]*axis[i-j] for j in range(i+1)) for i in range(65)]
ret = sum(fact(2*i)*v/36**i for i,v in enumerate(a))
assert (ret+3*hi*up(3*hi)/128)/6 < F(281,1000)

R, s, w = 2**24, 4096, F(1,4096)
kl, ku = 4*lo, 4*hi*up(F(3))
B = 5-2*F(281,1000)
d = F(1,1024)
# Direct unnormalized angular variance, using exp(-x) < 15!/x^15.
x = B*kl*R*d*d/2
scaled = 1/(B*(1-d)**2)+ku*R*hi**2*fact(15)/(2*x**15)
V = (up(scaled)+hi*up(2*ku/R))**2+ku*hi**2/(6*R)
U = 4*(R+s+F(1,2))/R + 1/(4*w*R)
y = F(2,25)+w*F(7,10)/lo
assert 0<y<1
exp_upper = sum(y**i/fact(i) for i in range(6)) + y**6/(fact(6)*(1-y))
assert V*U*exp_upper < F(9997,10000)
print("G(0)<0.281; exponentiated comparison <0.9997; gap >1/25 nat")
