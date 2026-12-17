"""Independent checks of finite formulas. No external dependencies."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import json
from verify import evaluate, verify


def check(cond):
    if not cond:
        raise ArithmeticError("comparison failed")


def law(n,b):
    def tail(k):
        return Q(1,2**(k-1)) * sum((-1)**r*comb(2,r)*Q(1,(k+r)**b) for r in range(3))
    return [1-tail(1)]+[tail(i)-tail(i+1) for i in range(1,n+1)]+[tail(n+1)]


def tree(x):
    # Each state is (energy, number of open leaves).
    states = [(k,1) for k in x]
    while len(states) > 1:
        nxt = []
        for (a,r),(b,s) in zip(states[::2],states[1::2]):
            nxt.append((a+b-1,r+s) if a+b else (0,0))
        states = nxt
    return states[0]


def direct(n,b):
    # Sum conditional survival squares over every subset of retained coordinates.
    mu = law(n,b)
    d = 2**n
    hit = []
    open_moments = [Q(0)]*(d+1)
    for x in product(range(n+2),repeat=d):
        prob = prod(mu[i] for i in x)
        mass, opened = tree(x)
        if mass > 0:
            hit.append((x,prob))
        for i in range(1,d+1):
            open_moments[i] += comb(opened,i)*prob
    q = sum(t for _,t in hit)
    sums = [Q(0)]*(d+1)
    for mask in range(2**d):
        fixed = [j for j in range(d) if mask & (1 << j)]
        groups = defaultdict(Q)
        for x,p in hit:
            groups[tuple(x[j] for j in fixed)] += p
        sums[len(fixed)] += sum(p*p/prod(mu[i] for i in group)
                                for group,p in groups.items())
    check(sums[0] == q*q and sums[-1] == q)
    return q, sums, open_moments


def spectrum(n,b):
    # Newton differences: interpolate Corr(z) from all d+1 nodes j/d.
    d = 2**n
    rows = [evaluate(n,b,Q(i,d)) for i in range(d+1)]
    values = [row["correlation"] for row in rows]
    basis = [Q(1)]
    coeff = [Q(0)]*(d+1)
    for k in range(d+1):
        for i,x in enumerate(basis):
            coeff[i] += x*values[0]/factorial(k)
        values = [y-x for x,y in zip(values,values[1:])]
        basis = [d*x-k*y for x,y in zip([0]+basis,basis+[0])]
    check(min(coeff) == coeff[0] == 0 and sum(coeff) == 1)
    check(sum(i*x for i,x in enumerate(coeff)) == rows[0]["spectral_mean"])
    if n <= 2:
        q, sums, opened = direct(n,b)
        for j,row in enumerate(rows):
            z = Q(j,d)
            both = sum(s*z**i*(1-z)**(d-i) for i,s in enumerate(sums))
            check(q == row["survival"] and both == row["joint_survival"])
        for r in range(1,d+1):
            moment = sum(comb(k,r)*c for k,c in enumerate(coeff))
            check(q*(1-q)*moment <= 4**r*opened[r])
    return coeff


if __name__ == "__main__":
    check(tree((0,1)) == (0,2) and tree((0,0)) == (0,0))
    check(tree((0,0,0,2)) == (0,2))
    check(tree((0,0,1,1)) == (0,2))
    for b in (1,2):
        for n in range(7):
            c = spectrum(n,b)
            print("b, depth, spectrum size, E[K]:",b,n,len(c)-1,
                  float(sum(i*x for i,x in enumerate(c))))
    print("Full mask sums through depth 2 and polynomial checks through depth 6 agree.")
    record = json.loads(Path(__file__).with_name("cubic.json").read_text())
    check(verify(record))
    variants = [record | {"values":record["values"] | {k:"0"}} for k in record["values"]]
    variants += [record | x for x in [dict(b=2),dict(b=True),dict(keep="1"),
                                      dict(keep=0.5),dict(depth=1),dict(unexpected=True)]]
    for other in variants:
        try:
            verify(other)
        except ValueError:
            continue
        raise ArithmeticError("bad certificate accepted")
    print("Invalid records rejected:",len(variants))
