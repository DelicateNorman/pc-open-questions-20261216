"""Exact limiting one-site trial checker. No finite-N or full-gap verdict."""
from fractions import Fraction as F
from itertools import accumulate
import json
from pathlib import Path
import sys

def need(ok, message):
    if not ok:
        raise ValueError(message)

def pair(row):
    need(type(row) is list and len(row) == 2 and
         all(type(x) is int for x in row) and row[1] > 0, 'expected [integer, positive denominator]')
    return F(*row)

def trial(a):
    """a[k-1] multiplies L_k; omit constants (they leave the quotient unchanged)."""
    v = sum(x*x for x in a)
    need(v > 0, 'constant trial')
    energy = sum(x*x for x in accumulate(reversed(a)))
    return F(energy, v)

def check(text):
    data = json.loads(text)
    need(type(data) is list and len(data) == 3, 'expected [coefficients, quotient, tolerance]')
    coeff, claim, tol = data
    need(type(coeff) is list and all(type(x) is int for x in coeff), 'integer coefficient list required')
    ratio = trial(coeff)
    gap = pair(tol)
    need(pair(claim) == ratio, 'incorrect limiting quotient')
    need(gap > 0 and F(1,4) < ratio < F(1,4) + gap, 'strict target missed')
    return ratio

def example(m):
    need(type(m) is int and m >= 1, 'positive integer required')
    a = [(-1)**i * (2 if i+1 < m else 1) for i in range(m)]
    return [a, [m, 4*m-3], [1,m]]

if __name__ == '__main__':
    try:
        need(len(sys.argv) == 2, 'usage: python3 verify.py trial.json')
        ratio = check(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except (ValueError, OSError, RecursionError) as e:
        print('REJECT:',e)
        sys.exit(1)
    print('VERIFIED limiting one-site quotient:',ratio)
