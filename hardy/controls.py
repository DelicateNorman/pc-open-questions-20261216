"""Negative and boundary controls for the packet inequality checker."""
from fractions import Fraction as Q
from flint import ctx
from verify import certify

ctx.prec=256
lo,hi,t,eps=map(Q,("0.74854895974","0.74854896","0.000026","0.000000007"))
# The two endpoints are tested as points as well as in the covered interval.
for z in (lo,hi):
    certify(z,z,t,eps,1)
bad=[
    (0,hi,t,eps,10),(lo,2,t,eps,10),(hi,lo,t,eps,5),
    (lo,hi,-t,eps,7),(lo,hi,t,-eps,5),(lo,hi,t,eps,0),
    (hi,hi,t,Q("0.000000009"),1),   # overclaim at the right endpoint
    (hi,hi,0,0,1),                 # no mixing
    (lo,hi,10*t,eps,32),           # excessive kinetic cost
    (Q(1),Q(1),t,0,1),             # fails to improve on the pair
]
for case in bad:
    try:
        certify(*case)
    except (ArithmeticError,ValueError):
        continue
    raise ArithmeticError(f"accepted a false or malformed certificate: {case}")
print("2 endpoints accepted; all",len(bad),"negative controls rejected")
