"""Independent bound using only the top tile and coarse strip estimates."""
from fractions import Fraction as Q

L=2**256
H=2**64
u=Q(3*256,20*2**128)
v=Q(4*64,2**32)
# The top-tile probability is at least 3/5. A prescribed horizontal
# segment fits with probability at least 1/4 given top size.
# At the inner size at least the first and last 4w rows are corridors.
assert Q(7,9)**2>Q(3,5) and Q(3,5)*8>4
var=Q(24*H+1,L//4)
outer_upper=Q(300*256,2**128)
inner_upper=Q(300*64,2**32)
mean=4*(Q(1,2**127)+outer_upper*inner_upper)/v
assert 8*var/v**2 < Q(1,100)
assert mean**2 < u/100
gap=Q(98,100)*u*v/16
assert L*gap>2**105
print("top-tile estimate alone gives L times error at least",int(L*gap))
