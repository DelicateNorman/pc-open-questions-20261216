"""Outward-rounded bounds on the entire depth interval. Requires python-flint."""
from flint import arb, ctx

ctx.dps = 100
HALF = arb(1)/2


def enclosure(low, high):
    """low and high are endpoints of a gamma cell; zero is a limiting value."""
    mu = high/high.tanh()-1
    b = low+low/low.tanh() if low != 0 else arb(1)
    j = high/high.sinh()
    t = arb(1)
    for _ in range(6):
        w = b*(1-(-low*t).exp())/low if low != 0 else t
        k = (b*t-(1+w).log())/t**2
        if not (k > 0 and mu > 0):
            raise ArithmeticError("indeterminate sign")
        t = mu/(k+HALF)
    r = high*mu/2
    return high*t, r/(k*(k+HALF)).sqrt(), r/((k+HALF)*(k/2+j*j/4)).sqrt()


def check(n, caps):
    if type(n) is not int or n < 1 or len(caps) != 3:
        raise ValueError("need positive cell count and three caps")
    rows = [enclosure(arb(i)/n, arb(i+1)/n) for i in range(n)]
    for i, row in enumerate(rows):
        for col, (v, cap) in enumerate(zip(row, caps)):
            if not (v > 0 and v < arb(cap)):
                raise ArithmeticError(f"uncertified: cell {i}, column {col}")
    print(n, "cells; caps verified:", *caps)
    print("approximate largest bounds:", *(max(float(v) for v in vs) for vs in zip(*rows)))


if __name__ == "__main__":
    check(128, ("0.083", "0.045", "0.060"))
    print("gamma=0.3, bounds:", *(v.str(15) for v in enclosure(arb(3)/10, arb(3)/10)))
    for col in range(3):
        caps = ["0.083", "0.045", "0.060"]
        caps[col] = ("0.081", "0.043", "0.058")[col]
        try:
            check(128, caps)
        except ArithmeticError as err:
            if f"column {col}" not in str(err):
                raise
            print("rejected tightened target:", err)
        else:
            raise AssertionError("negative control passed")
