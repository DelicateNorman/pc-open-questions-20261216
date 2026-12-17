"""Exact arithmetic for rho=(sqrt(2)-1)/2."""
from math import isqrt


def floor_mul(n):
    if n<0:
        return -floor_mul(-n)-1
    return (isqrt(2*n*n)-n)//2


def near(n):
    if n<0:
        return -near(-n)
    return (isqrt(2*n*n)-n+1)//2


def forbidden(r):
    # rho <= {r rho} <= 1-rho. Handle the equality r=1.
    assert r>=1
    return floor_mul(r+1)==floor_mul(r)==floor_mul(r-1)
