"""Check a denominator obstruction, conditional on Dahne & Salvy, Table 3, T8.
No floating point arithmetic. This does NOT verify their PDE computation.
Run: python3 verify.py
"""
from fractions import Fraction as F
from math import gcd, isqrt

rounded = '5.15914564246654171122167486259935018931517005664620816630858031086922413365742186774243415327168103656498'
places = len(rounded.split('.')[1])
assert places == 104
unit = F(1, 10**places)
lo, hi = F(rounded)-unit/2, F(rounded)+unit/2
a,b = 23920895895090442136235690831138623832636947706585376,26203811175744757331083572249823899408501649929047537
c,d = 12890796727135808022806828054277262111801078128545489,14121043159261577065925470128206319613832790055587342

def eigen(x):
    return 2*x*(2*x+1)

def valid(A,B,C,D):
    if not (0 < A < B and 0 < C < D and B*C-A*D==1):
        return False
    return eigen(F(A,B)) < lo <= eigen(F(A+C,B+D)) <= hi < eigen(F(C,D))

assert valid(a,b,c,d)
assert not valid(a+1,b,c,d)
assert not valid(c,d,a,b)
assert not valid(a,b,2*c,2*d)
assert not valid(a+c,b+d,c,d)  # mistakenly cut the enclosure in two
q=b+d
assert gcd(a+c,q)==1 and q>4*10**52
print('Farey certificate verified; minimum denominator in rounded cell:',q)

# Independent route: invert the cell using directed integer square roots.
# The nearest bounded-denominator rational to its middle must be in this
# symmetric outer interval if it contains any rational of such denominator.
scale=10**145
def lower_sqrt(x):
    return isqrt((x.numerator*scale**2)//x.denominator)
left=F(lower_sqrt(1+4*lo)-scale,4*scale)
right=F(lower_sqrt(1+4*hi)+1-scale,4*scale)
assert 0 < left and eigen(left)<=lo and hi<eigen(right)
mid=(left+right)/2
def possible(n):
    return left<=mid.limit_denominator(n)<=right
l,r=1,10**54
assert not possible(l) and possible(r)
while r-l>1:
    m=(l+r)//2
    if possible(m):r=m
    else:l=m
best=mid.limit_denominator(r)
assert r==q and best==F(a+c,b+d) and lo<=eigen(best)<=hi
assert left>F('0.91287850208722812548') and right<F('0.91287850208722812549')
print('Independent continued fraction search:',best)
print('Not excluded by rounding; NOT an identity for the actual exponent.')
