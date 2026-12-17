"""Second certificate: rational inequalities only, no interval package or log."""
from fractions import Fraction as F
from math import factorial, ceil

def series(x, parity):
    # parity 0: cosh x; parity 1: sinh(x)/x with its limit at 0
    return sum(x**j/factorial(j+parity) for j in range(0, 21, 2))

def cell(left, right):
    tail = F(2, factorial(22))
    lower_b = left + series(left, 0)/(series(left, 1)+tail)
    upper_mu = (series(right, 0)+tail)/series(right, 1)-1
    lower_j = 1/(series(right, 1)+tail)
    t = F(1)
    for _ in range(6):
        a = left*t
        w = lower_b*t*(1-a/2+a*a/6)
        k = (lower_b*t-w+3*w*w/(6+4*w))/(t*t)
        if not (k > 0 and w > 0 and lower_j > 0):
            raise ArithmeticError("sign")
        t = F(ceil(10**10 * upper_mu/(k+F(1,2))), 10**10)
    v = (right*upper_mu)**2/(2+4*k)
    return (right*t)**2, v/k, v/(k/2+lower_j**2/4)


if __name__ == "__main__":
    n = 200
    rows = [cell(F(i,n), F(i+1,n)) for i in range(n)]
    for name, col, cap in zip(("trough", "rms", "first"), zip(*rows), (83,45,60)):
        upper = max(col)
        if not (0 < upper < F(cap,1000)**2):
            raise ArithmeticError(name)
        print(name, "squared < ", F(cap,1000)**2, "; largest squared bound ~", float(upper))
    print("exact checks:", n, "cells x 3 targets")
