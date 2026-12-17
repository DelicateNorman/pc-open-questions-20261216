"""Exercise the finite certificate and check angular bin conventions."""
import json
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import floor
from verify import verify, unique

if not __debug__:
    raise RuntimeError("enable assertions")

sample = json.loads(Path(__file__).with_name("example.json").read_text())
assert verify(sample)>0
assert verify(dict(sample, radius=2**22, extra=2048,
                   angle_slack="1/512", cut_width="1/2048", gap="1/40"))>0
bad = [dict(sample,**delta) for delta in [
    {"radius":1},{"radius":True},{"extra":-2},{"gap":0.04},{"gap":"1/24"},
    {"gap":"-1/10"},{"radius":4096},{"extra":2**23},{"angle_slack":1},
    {"angle_slack":0},{"cut_width":"44/7"},{"cut_width":0},{"beta_warm":5},
    {"beta_cold":"1/2","beta_warm":"1/4"},{"beta_warm":"1/0"},
    {"beta_cold":False},{"unverified":0}]]
for obj in bad:
    try:
        verify(obj)
    except (ValueError,ZeroDivisionError):
        continue
    raise RuntimeError("unexpected acceptance")
try:
    json.loads('{"radius":4,"radius":8}', object_pairs_hook=unique)
except ValueError:
    pass
else:
    raise RuntimeError("duplicate accepted")
print("2 comparisons certified, 18 rejected")

# Units of one turn, including antipodes and exact sector boundaries.
tests = 0
for r in (2,3,4,7,16):
    grid = [F(j,2*r) for j in range(-r,r+1)]
    for t,x,y in product(grid, repeat=3):
        diff=(floor(r*(t+x))-floor(r*(t+y)))%r
        assert min(diff,r-diff)<=r*abs(x-y)+1
        tests+=1
print(tests, "modular rounding checks")
