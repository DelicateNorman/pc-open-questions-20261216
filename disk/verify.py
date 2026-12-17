"""Exact controls for the two explicit families; no universal bound is inferred."""
from fractions import Fraction as Q


def parameters(n):
    if type(n) is not int or n < 3:
        raise ValueError("dimension")
    H = Q(n, n - 2)**2
    t = max(Q(1, 2), (H - 1)/(H - Q(1, 3)))
    L = H/(H - 1) if H > 2 else 4/H
    U = 1/(t*(1-t)*H)
    return H, t, L, U


def radius(real, imag2):
    if real == imag2 == 0:
        return Q(0)  # no constraint
    if real >= 0 or imag2 < 0:
        raise ValueError("not a decaying mode")
    return -(real**2 + imag2)/(2*real)


def diagonal(n, s):
    """One jump. Entry pairs encode a + i sqrt(s) b by (a,b)."""
    H, _, _, _ = parameters(n)
    if type(s) not in (int, Q) or s < 0:
        raise ValueError("s")
    s = Q(s)
    entries = [(Q(1), Q(1)), (Q(1), Q(-1)), (-Q(2, n-2), Q(0))]
    R = Q(0)
    for a,b in entries:
        for c,d in entries:
            real = a*c + s*b*d - (a*a + c*c + s*(b*b+d*d))/2
            R = max(R, radius(real, s*(b*c-a*d)**2))
    t = min(Q(1), (H+s)/(2*H))
    # Variance on (t/2,t/2,1-t). Any imbalance subtracts s*(p-q)^2.
    probs = [t/2, t/2, 1-t]
    avg = sum(p*a for p,(a,b) in zip(probs, entries))
    nu = sum(p*((a-avg)**2+s*b*b) for p,(a,b) in zip(probs, entries))
    return R, nu


def pauli(n):
    H, t, _, _ = parameters(n)
    B = H*(2*t-1)/(1-2*t/3)
    peak = (H+B)/(2*(H+B/3))
    assert B >= 0 and peak == t
    nu = (H+B)*peak - (H+B/3)*peak**2
    R = max(2*B/3, (H+B)/4)
    return R, nu, 1+B


def validate(n, family, s, R, nu):
    if not all(type(x) in (int, Q) for x in (s,R,nu)):
        return False
    if family == "diagonal":
        true_values = diagonal(n, s)
    elif family == "pauli" and s == 0:
        true_values = pauli(n)[:2]
    else:
        return False
    return true_values == (R,nu)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    from collections import Counter
    counts = Counter()
    def check(*args):
        ok = validate(*args)
        counts[ok] += 1
        return ok
    print("n lower upper exact diagonal control R/nu at s=max(H-2,1/10000)")
    for n in range(3, 201):
        H,t,L,U = parameters(n)
        assert (t/3 > (1-t)/(n-2) and 1-t/3 >= H*(1-t))
        assert (L == U) == (n >= 9) and L <= U
        r,p,g = pauli(n)
        assert g == U*p and r <= p
        assert check(n, "pauli", 0, r, p)
        assert not check(n, "pauli", 0, g, p)
        for s in (0, H, H+1, Q(1,10**20), max(H-2,Q(1,10000))):
            R,nu = diagonal(n,s)
            assert R/nu <= L
            assert check(n,"diagonal",s,R,nu)
            assert not check(n,"diagonal",s,R+Q(1,10**30),nu)
            assert not check(n,"diagonal",s,R,nu+Q(1,10**30))
            if s == 0:
                assert R == nu
        assert n >= 7 or R/nu == L
        if n <= 10:
            print(n,L,U,R/nu)
    assert check(3,"diagonal",7,8,Q(64,9))
    assert not check(3,"diagonal",7,8,7.111111111111111)
    assert not check(9,"diagonal",0,1,Q(81,196))
    assert not check(3,"pauli",1,1,1)
    for n,s in ((2,0),(True,0),(4,-1),(3,Q(-1,20))):
        try:
            diagonal(n,s)
        except ValueError:
            continue
        raise AssertionError((n,s))
    print("198 dimensions;", counts[True], "positive controls;", counts[False],
          "mismatches and 4 invalid inputs rejected")
