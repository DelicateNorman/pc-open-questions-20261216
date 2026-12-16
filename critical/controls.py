"""Checks on malformed certificates and deliberately false claims."""
from fractions import Fraction as F
from itertools import product
import json
from verify import check, trial, example
from replay import replay, direct

count = 0
for m in range(1,6):
    for a in product(range(-2,3),repeat=m):
        if any(a):
            assert trial(a) == direct(a)
            count += 1
print(count,'nonconstant vectors checked in two bases')
for m in (1,2,3,8,20,50,100):
    text=json.dumps(example(m))
    assert check(text)==replay(text)==F(m,4*m-3)
    print(m,check(text),'excess',check(text)-F(1,4))
bad=['not json', '[]', 'null', '[[],[1,4],[1,1]]']
for record in (
    [[0],[0,1],[1,1]], [[1],[1,1],[3,4]], [[1],[1,1],[1,10]],
    [[1],[1,4],[1,1]], [[1],[1,1],[0,1]], [[1],[1,1],[1,0]],
    [[1],[1,1],[-1,-1]], [[1.0],[1,1],[1,1]], [[True],[1,1],[1,1]],
    [[1],[True,1],[1,1]], [[1],[1,0],[1,1]], [[1],[1,1],[1,1],0],
    [example(20)[0],[20,77],[1,103]], [example(20)[0],[20,80],[1,100]]
):
    bad.append(json.dumps(record))
for f in (check,replay):
    for b in bad:
        try:
            f(b)
        except ValueError:
            continue
        raise AssertionError((f,b))
print(len(bad),'invalid or false certificates rejected by both methods')
