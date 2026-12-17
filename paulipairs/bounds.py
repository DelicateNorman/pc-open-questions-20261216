"""Integer-only audit of the dimension and Hadamard bounds in compression.md."""
from itertools import product
from math import prod
from fractions import Fraction as Q

# A block difference has squared norm 0, 1, 2 or 4.
# It is even entrywise exactly in the first and last cases.
def row_bound(n):
    top=0
    for z in product((0,1,2,4),repeat=n):
        d=4 if all(x in (0,4) for x in z) else 1
        top=max(top,sum(z)//d)
    return top


short,long=row_bound(2),row_bound(8)
assert (short,long)==(6,30)
limits=[]
for j in range(3):
    # p variables, t independent short rows, r total rank.
    best=0
    for p in range(65):
        for r in range(p+1-j):
            for t in range(max(0,p-15),r+1):
                best=max(best,short**t*long**(r-t)*16**j)
    limits.append((best.bit_length()-1)//2)
    print("extra rows",j,"maximum squared product",best,"valuation bound",limits[-1])
assert limits==[100,99,99]
N=103
cut=50
assert N>=3+limits[0]
assert 2*cut>limits[2]
assert N>3+limits[1]
lags=prod(1+2**i for i in range(1,5))
assert lags==2295 and 2*lags*2**(cut-1)<2**N
print("avoidance union bound after parity restriction:",Q(2*lags*2**(cut-1),2**N))
print("phase exponent",N,"hierarchy level",N+5)
