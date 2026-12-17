"""Check rational shell constants, or the sufficient test at integers Z,k."""
from fractions import Fraction as F
from math import isqrt
import sys


def need(condition):
    if not condition:
        raise ArithmeticError("certificate failed")


def margin(cutoff=64,spins=2):
    lo=F(314,100)
    hi=F(22,7)
    root_hi=F(1415,1000)
    need(root_hi**2>2 and hi**2<10)
    A=4*lo*(F(7,6)-1/(4*lo**2))
    B=4*hi**3*(F(7,6)+1/(4*lo**2))
    need(B/(2*A)<F(21,4))
    need(A/(3*hi**2*2*root_hi)>F(17,100))
    need(isqrt(cutoff)**2==cutoff)
    volume=F(17,100)*cutoff*isqrt(cutoff)*F(spins,2)
    return F(1,2)-F(3,20)-F(21,4*cutoff)-8*(1+F(5,cutoff))/volume


def sufficient(Z,k):
    if not (type(Z) is int and type(k) is int and 1<=k<=Z):
        raise ValueError("expected integers 1 <= k <= Z")
    # (k+1)(2k+1) >= 72 Z^(2/3), cubed exactly.
    return ((k+1)*(2*k+1))**3>=72**3*Z**2


if __name__=="__main__":
    c=margin()
    need(c==F(14699,87040) and c>F(1,6))
    need(margin(49)<F(1,6) and margin(spins=1)<F(1,6))
    print("shell coefficient:",c,"above 1/6 by",c-F(1,6))
    if len(sys.argv)==3:
        try:
            ok=sufficient(int(sys.argv[1]),int(sys.argv[2]))
        except ValueError as e:
            sys.exit(str(e))
        if not ok:
            sys.exit("Not certified by this estimate; no implication of failure.")
        print("Strict plate inequality follows from the shell estimate.")
    elif len(sys.argv)!=1:
        sys.exit("usage: verify.py [Z k]")
