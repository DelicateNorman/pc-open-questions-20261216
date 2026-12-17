"""Rational enclosures for the radial constant and checkable strict comparisons."""
from fractions import Fraction as Q


def bounds(n):
    if type(n) is not int or not 0 <= n <= 1024:
        raise ValueError("choose index 0 through 1024")
    b = total = Q(1)
    for j in range(1,n+1):
        b *= Q(2*j-1,2*j)
        total += b*b/(4*j+1)
    low = total + b*b*Q((4*n+1)*(4*n+5),64*(n+1)**2)
    return low, low + b*b*Q(1,50*(n+1)**4)


def certify(lam, mu, f, kind, n=160, width=None):
    """True certifies the stated claim only. False can mean insufficient precision."""
    exact = lambda z: type(z) in (int, Q)
    if not all(map(exact,(lam,mu,f))) or mu <= 0 or 3*lam+2*mu <= 0 or f < 0:
        return False
    if type(n) is not int or not 0 <= n <= 1024:
        return False
    ratio = (Q(lam)+2*mu)/mu
    if kind == "general":
        return width is None and f*f < 3*ratio*ratio
    low, high = bounds(n)
    if kind == "symmetric":
        return width is None and f < 2*ratio*low
    if kind == "positive-defect":
        # Annular width T in logarithmic radius. Not a solution of the contact law.
        return (exact(width) and width > 2 and
                2*f*(width-2) > 4*ratio*high*width)
    return False


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for n in (0,1,8,32,160):
        l,h = bounds(n)
        assert l < h
        if n:
            assert old_l < l < h < old_h
        old_l,old_h = l,h
    for factor in (1,6):
        scale = 10**12
        print((factor*l*scale)//1, "<", factor, "* S * 10^12 <",
              -((-factor*h*scale)//1))
    yes = [
        (1,1,5,"general"), (1,1,0,"general"),
        (0,1,Q(17,5),"general"), (-1,2,2,"general"),
        (1,1,Q(6565318845679,10**12),"symmetric"),
        (1,1,7,"positive-defect",160,40)]
    no = [
        (1,1,6,"general"), (1,1,Q(656531884568,10**11),"symmetric"),
        (1,1,6*l,"symmetric"), (1,1,7,"symmetric"),
        (1,1,7,"positive-defect",160,20),
        (1,1,7,"positive-defect",160,0),
        (1,1,7,"nonexistence",160,40),
        (-2,3,0,"general"), (1,0,2,"general"),
        (1,1,-1,"symmetric"), (1,1,1.0,"general"),
        (1,True,1,"general"), (1,1,4,"symmetric",-1),
        (1,1,4,"symmetric",1,4)]
    assert all(certify(*a) for a in yes)
    assert not any(certify(*a) for a in no)
    print(len(yes), "certified comparisons;", len(no), "negative controls rejected")
