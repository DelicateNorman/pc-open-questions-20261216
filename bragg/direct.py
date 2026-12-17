"""Compare the certified window minorants with direct high precision sums."""
from itertools import combinations, product
import mpmath as mp

from verify import bounds
mp.mp.dps=65
rho=(mp.sqrt(2)-1)/2
def real(q):
    return mp.mpf(q.numerator)/q.denominator


def direct(n):
    # Generate allowed separations by Beatty intervals; no rounding classifier.
    legal={int(k/rho)+j for k in range(1,n+1) for j in (0,1)}
    terms=[mp.expj(2*mp.pi*rho*j) for j in range(n)]
    best=mp.inf
    for rev,(lo,cost) in zip(product((0,1),repeat=n),bounds(n),strict=True):
        bits=rev[::-1]
        loc=[j for j in range(n) if bits[j]]
        I=abs(sum(terms[j] for j in loc)/mp.mpf(n))**2
        E=sum(not any(bits[j:j+5]) for j in range(n-4))
        for a,b in combinations(loc,2):
            if b-a not in legal:
                E+=mp.power(b-a,-mp.mpf("1.5"))
        assert real(lo)<I+mp.mpf("1e-59")
        assert real(cost)<E+mp.mpf("1e-59")
        best=min(best,I+mp.mpf("0.17")*E)
    print(2**n,"word comparisons at length",n,"direct minimum with weight 0.17",mp.nstr(best,18))
for size in (8,10):
    direct(size)
