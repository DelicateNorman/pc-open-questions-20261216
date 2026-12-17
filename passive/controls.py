"""Reject invalid parameters, lower-order leakage and angular sign mistakes."""
from fractions import Fraction
from verify import verify, kernels, parameters, h, r

L,t=parameters()
P=kernels()
bad=[
    (L-1,t,P), (L,0,P), (L,-t,P),
    (L,Fraction(1,L),P),  # insufficient escape bound
    (L,Fraction(1,2*L),P),  # cubic not controlled
    (L,t,P[:-1]),(L,t,[P[0]+r**6]+P[1:]),
    (L,t,P[:-1]+[-P[-1]]),
    (L,t,P[:-1]+[P[-1].subs(h,1)]),
]
for j,cert in enumerate(bad):
    try:
        verify(*cert)
    except ValueError:
        continue
    raise ArithmeticError(f"accepted false claim {j}")
for candidate in (t,t/2):
    if verify(L,candidate,P)<=0:
        raise ArithmeticError("failed valid control")
print(len(bad),"invalid certificates rejected; two positive cases passed")
