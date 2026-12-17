"""Exact finite-depth calculations for two infinite-support critical laws."""
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import json
import sys


def tail(b, k):
    # P(X_0 >= k), k >= 1. Here b = alpha-2.
    return (Q(1, k**b)-Q(2, (k+1)**b)+Q(1, (k+2)**b))/2**(k-1)


def initial(n, b):
    tails = [Q(1)]+[tail(b, k) for k in range(1, n+2)]+[Q(0)]
    denom = lcm(*(x.denominator for x in tails))
    counts = [int((x-y)*denom) for x,y in zip(tails,tails[1:])]
    if min(counts) < 0 or sum(counts) != denom:
        raise ArithmeticError("invalid law")
    return counts, denom


def merge(i, j, cap):
    return min(cap, max(0, i+j-1))


def joint(n, counts, den, z):
    # Pair law: keep the first value in the replica, or redraw independently.
    u, v = z.numerator, z.denominator
    pair = {(i,j): ((u*den*x if i == j else 0)+(v-u)*x*y)
            for i,x in enumerate(counts) for j,y in enumerate(counts)}
    total = den**2*v
    for cap in range(n, 0, -1):
        out = {}
        for (i,j), x in pair.items():
            for (a,b), y in pair.items():
                key = (merge(i,a,cap), merge(j,b,cap))
                out[key] = out.get(key,0)+x*y
        pair = out
        total *= total
        if sum(pair.values()) != total:
            raise ArithmeticError("lost mass")
    if pair[0,1] != pair[1,0]:
        raise ArithmeticError("replica symmetry")
    return Q(pair[1,1],total), Q(pair[1,1]+pair[1,0],total)


def single(n, b, counts, den):
    # Single-leaf influence for all needed thresholds, without the 2^k tilt.
    hit = [sum(counts[k+1:]) for k in range(n+1)]
    cross = [x*(den-x) for x in hit]  # denominator den^2
    g = 2-Q(1,2**b)
    product = Q(1)
    for cap in range(n, 0, -1):
        product *= g
        g = (g*g+Q(counts[0],den)**2)/2
        cross = [2*den*sum(counts[h]*cross[k+1-h] for h in range(k+2))
                 for k in range(cap)]
        out = [0]*(cap+1)
        for i,x in enumerate(counts):
            for j,y in enumerate(counts):
                out[merge(i,j,cap)] += x*y
        counts, den = out, den**2
    q = Q(counts[1],den)
    return q, product, Q(cross[0],den**2)/(q*(1-q))


def evaluate(n,b,z):
    if type(n) is not int or not 0 <= n <= 9:
        raise ValueError("depth must be an integer from 0 through 9")
    if type(b) is not int or b not in (1,2):
        raise ValueError("supported b: 1 and 2")
    if not isinstance(z,Q) or not 0 <= z <= 1:
        raise ValueError("keep probability must be rational in [0,1]")
    counts, den = initial(n,b)
    q, product, mean = single(n,b,counts,den)
    both, marginal = joint(n, counts, den, z)
    corr = (both-q*q)/(q*(1-q))
    if marginal != q or not 0 <= corr <= z or not 1 <= mean <= 2**n:
        raise ArithmeticError("inconsistent calculations")
    return dict(survival=q, product=product, spectral_mean=mean,
                joint_survival=both, correlation=corr)


def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate field")
    return data


def verify(record):
    if not isinstance(record,dict) or set(record) != {"depth","b","keep","values"}:
        raise ValueError("expected depth, b, keep and values")
    if not isinstance(record["keep"], str):
        raise ValueError("use a quoted fraction")
    answer = evaluate(record["depth"],record["b"],Q(record["keep"]))
    values = record["values"]
    if not isinstance(values,dict) or set(values) != set(answer):
        raise ValueError("incomplete or unexpected claims")
    for k,x in answer.items():
        if not isinstance(values[k], str) or Q(values[k]) != x:
            raise ValueError("incorrect claim: "+k)
    return True


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 -B verify.py record.json")
    record = json.loads(Path(sys.argv[1]).read_text(),object_pairs_hook=unique)
    verify(record)
    print("Verified five exact finite quantities at depth",record["depth"],
          "and b =",record["b"],"only. No limiting claim tested.")
