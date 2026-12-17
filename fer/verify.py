"""Exact rational checks of the implications in two.md; no external packages."""
from fractions import Fraction as F

a, b = F(1,10), F(2,5)
lr, le = F(97,100), F(98,100)
vmax, vmin = F(22,1000), F(1,80)
delta = F(35,100000)
loss = F(4,10**8)


def check(eps, radial, transverse, W, lower):
    def require(value, tag):
        if not value:
            raise ArithmeticError(tag)
    require(3*eps < delta**2, "two-step defect")
    require(1-b*b/9 > transverse and F(4,3)-F(8,15)*b*b > F(124,100),
            "small-angle bounds")
    require(F(19,9) < F(9,4), "global weight")
    require(1-b*b > F(9,10)**2, "radial square root")
    require(1-b*b/(3*F(19,10))-radial > 0 and
            (1-b*b/(3*F(19,10))-radial)**2*a > delta**2, "radius")
    # c t^3 + delta sqrt(c t^3) < target, c=1/3
    def upper(t, target):
        d = target-t**3/3
        require(d > 0 and d*d > delta**2*t**3/3, "speed primitive")
    upper(a,F(35,100000))
    upper(b,vmax)
    h = (b**3-a**3)/3
    gap = F(2,3)*(radial*transverse)**2*h-W
    require(gap > 0 and gap**2 > delta**2*h, "window mass")
    require(delta/W < F(3,100), "primitive ratio")
    # norm of the second target minus the radial unit vector
    require(1-vmax**2 > F(999,1000)**2 and
            2/(1+F(999,1000)) < 3*F(58,100)**2, "second direction")
    q = F(15,100)*transverse*radial**2-b/3
    require(q > 0 and 3*a*q*q > delta**2, "weighted derivative")
    require((F(124,100)/(6*b))**2 > lower**2*(F(1,3)+F(15,100)**2),
            "direction lower bound")
    # Split the last radical comparison via a rational intermediate.
    c = F(253,1000)
    require(lower > c and (lower-c)**2 > F(58,100)**2*F(103,100)**3,
            "separation")
    require(c*c*W**3 > delta**2, "strict contradiction")
    return c*c*W**3-delta**2


if __name__ == "__main__":
    row = [loss,lr,le,vmin,F(86,100)]
    print("last squared margin", check(*row))
    for col, bad in enumerate((2*loss, F(99,100), F(999,1000), F(13,1000), F(87,100))):
        modified = row.copy()
        modified[col] = bad
        try:
            check(*modified)
        except ArithmeticError as e:
            print("rejected",bad,e)
        else:
            raise AssertionError("invalid chain passed")
