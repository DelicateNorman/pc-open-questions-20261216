"""Check padded language and normalized winding identities on small words."""
from itertools import product
from rotation import floor_mul, near, forbidden
from phase import cell


def legal(seq):
    if "00000" in seq:
        return False
    m=int(seq,2)
    return all(not (m & (m>>r)) for r in range(1,len(seq)) if forbidden(r))


def rotations(w):
    # Test phases at the w+1 breakpoints (coding is right-continuous).
    return {''.join(str(floor_mul(t+i)-floor_mul(t+i-1)) for i in range(w))
            for t in range(1-w,2)}


def padded(w):
    words=rotations(w)
    assert len(words)==w+1
    central=set()
    for v in range(1<<(w+8)):
        seq=bin(v|(1<<(w+8)))[3:]
        if legal(seq):
            central.add(seq[4:-4])
    assert central==words
    return 1<<(w+8)


def periodic(bits):
    w=len(bits)
    a=[cell([bits[(i+j)%w] for j in range(-4,1)])[0] for i in range(w)]
    # Sum nearest-integer parts over origins; integral branch of the cocycle.
    def jumps(k):
        return [near(k+a[i]-a[(i+k)%w]) for i in range(w)]
    shift=[sum(jumps(k)) for k in range(21)]
    # Uniform recursive splits: compare direct carry sum and the interval weights.
    from fractions import Fraction as F
    e=[0,0]+[F(2*sum(shift[1:k]),k-1)-shift[k] for k in range(2,21)]
    for k in (2,3,9,20):
        rhs=e[k]+sum((2*F(1,r)+F(2*(k-r-1),r*(r+1)))*e[r]
                     for r in range(2,k))
        assert rhs==k*shift[1]-shift[k]


if __name__=="__main__":
    print(sum(padded(n) for n in range(1,11)),"padded words; central language exact")
    tests=0
    for n in range(1,11):
        for bits in product((0,1),repeat=n):
            periodic(bits)
            tests+=1
    print(tests,"periodic tests of expected triangle sum at four scales")
