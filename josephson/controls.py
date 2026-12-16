"""Boundary examples and negative controls independent of the optimum search."""
from fractions import Fraction as Q
import verify as v


def need(c):
    if not c:
        raise AssertionError("control failed")


def fast_channel():
    # exp(q_m)=max(1, a/(2m+1)). The velocity constraint alone is insufficient.
    a=Q(11,2)
    seq=[max(Q(1),a/r) for r in range(1,20,2)]
    t=[((x*x-1)/(x*x+1))**2 for x in seq]
    for j in range(len(seq)-1):
        need(1<=seq[j]/seq[j+1]<=Q(2*j+3,2*j+1))
    alpha=3*sum(x*x for x in t)/(2*sum(t))-1
    need(alpha>Q(8663,100000))
    # At nodes 7 and 13 transmission is zero. The graph bound at the
    # head and the two-zero Schwarz bound are incompatible.
    need(t[3]==t[6]==0 and (a-1)/(a+1)>Q(9,14))
    print("Abstract channel, quartic value (rounded)",float(alpha))

def corrupt():
    # The comparison without the two prices, and one with almost all
    # weight removed, must fail in the neighborhood of a=11/2.
    original=v.TESTS
    oldend=v.END
    try:
        for tests in [(),((7,13,Q(1,20),Q(1,20),Q(1,1250)),)]:
            v.TESTS=tests
            try:
                list(v.cells())
            except ArithmeticError as err:
                need("unresolved" in str(err))
            else:
                raise AssertionError("bad comparison accepted")
        for tests,end in [(original,51), (original+original,701),
                          (((7,13,Q(4,5),Q(1,2),Q(1,1250)),),701),
                          (((7,12,Q(1,2),Q(1,2),Q(1,1250)),),701)]:
            v.TESTS=tests
            v.END=end
            try:
                v.global_bounds()
            except ArithmeticError:
                continue
            raise AssertionError("unsafe hypothesis accepted")
    finally:
        v.TESTS,v.END=original,oldend
    print("Six invalid certificate choices rejected.")


def sharp_functional():
    # Arbitrary rational points; f is the Blaschke product in the proof.
    for i,j,k,l,M in v.TESTS:
        u,w=Q(i-1,i+1),Q(j-1,j+1)
        b=u*w
        f=lambda z:(u-z)*(w-z)/((1-u*z)*(1-w*z))
        need(f(0)==b and f(u)==0 and f(w)==0)
        # Reversing the second coefficient's sign fails on f(z)=z.
        need(((1-u*u)+(1-w*w))*u*w*(1-u*w)/(w-u)>b)
    print("Both Blaschke constants attained; two wrong signs detected.")


if __name__=='__main__':
    fast_channel()
    sharp_functional()
    corrupt()
