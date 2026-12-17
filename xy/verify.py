"""Finite checks of the cube projection and constants (Python standard library)."""
from fractions import Fraction as F
from math import factorial


def demand(test, name):
    if not test:
        raise ArithmeticError(name)


def odd_table(values, start, width):
    # Simultaneously flip all bits in a block of consecutive coordinates.
    mask = (1 << width)-1
    table = [0]*(mask+1)
    for row, value in enumerate(values):
        table[(row >> start) & mask] += value
    return [F(v-table[j ^ mask], 2*(len(values) >> width))
            for j,v in enumerate(table)]


def check(values, parent, width):
    mask = (1 << width)-1
    children = [odd_table(values, i, width) for i in range(0,16,width)]
    full, approx, residual = [0]*3
    for row, value in enumerate(parent):
        proj = sum(t[(row >> (width*i)) & mask] for i,t in enumerate(children))
        full += value**2
        approx += proj**2
        residual += (value-proj)**2
    demand(approx == sum(x*x for t in children for x in t)*(len(values) >> width),
           "disjoint children")
    demand(full == approx + residual, "orthogonality")
    demand(residual > 0 and approx > 0, "degenerate test")
    return [str(x/len(values)) for x in (full, approx, residual)]


def split_test():
    # Finite Haar model: 16 independent bits, polynomial in their signs.
    # Include even parts, a three-site interaction and a cross-child term.
    terms = {0:3, 3:11, 7:5, 0x421:13, 0xf731:-4}
    terms.update({1 << j: j-5 for j in range(16)})
    values = [sum(v*(-1)**((j&m).bit_count()) for m,v in terms.items())
              for j in range(1 << 16)]
    parent = odd_table(values,0,16)
    expected = sum(v*v for m,v in terms.items() if m.bit_count()%2)
    demand(sum(x*x for x in parent)==len(values)*expected, "Walsh energy")
    for width in (1,4):
        print("child bits",width,"parent, children, residual",check(values,parent,width))
    for name, wrong in [
            ("single-bit flip", [F(v-values[i^1],2) for i,v in enumerate(values)]),
            ("scaled projection", [v*2 for v in parent])]:
        try:
            check(values,wrong,4)
        except ArithmeticError as exc:
            demand(str(exc)=="orthogonality","unexpected failure")
            print("rejected",name)
        else:
            raise AssertionError("faulty projection passed")

def constants():
    # First omitted cosh term and twice it cover the remainder.
    cosh_upper = sum(F(1,factorial(k)) for k in range(0,12,2))+F(2,factorial(12))
    demand(4*(cosh_upper-1)<3, "upper mgf")
    demand(F(1,2)/(1+F(1,8))>F(3,8), "lower mgf")
    demand(F(3,8)*4==F(3,2) and 3*4**2==48 and F(1,4)**2/4==F(1,64),
           "variance budget")
    # Independent enumeration of surviving set partitions of five positions.
    def partitions(n):
        if not n:
            yield []
            return
        for p in partitions(n-1):
            yield p+[(n,)]
            for j,block in enumerate(p):
                yield p[:j]+[block+(n,)]+p[j+1:]
    all_p = list(partitions(5))
    parts = [p for p in all_p if all(len(g)>1 for g in p)]
    bound = sum(factorial(len(p)-1)*2**(5-2*len(p)) for p in parts)
    demand(len(all_p)==52 and len(parts)==11 and F(bound,64)==F(7,16),
           "cumulant bound")
    print("partitions, surviving, cumulant, final",len(all_p),len(parts),bound,F(bound,64))
    # Disk identity on z^m conjugate(z)^n at r=1.
    for m in range(13):
        for n in range(13):
            disk = n*(n-1)*(F(1,m+1)-F(1,m+2)) if m==n-2 else 0
            demand(disk == int(n-m==2), "disk kernel")
    print("169 monomials and MGF constants checked")


if __name__=="__main__":
    constants()
    split_test()
