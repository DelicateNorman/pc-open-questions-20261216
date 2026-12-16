"""Independent integration in z=cos(x), positive arcsine measure."""
from sympy import Poly, symbols, binomial, Rational
z=symbols('z')
def lap(P):
    return ((1-z*z)*P.diff().diff()-z*P.diff()).as_poly(z)
def W(P):
    Q=lap(P)
    return P*lap(Q)-(1-z*z).as_poly(z)*P.diff()*Q.diff()
def avg(P):
    return sum(c*binomial(d,d//2)*Rational(1,2**d) for (d,),c in P.terms() if d%2==0)
def check(a):
    T,U=Poly(1,z),Poly(z,z)
    u=Poly(0,z)
    for c in a:
        u+=c*T
        T,U=U,Poly(2*z,z)*U-T
    assert avg(u)==0
    j=W(u)
    du=lap(lap(u))
    b=(W(u+du)-W(u-du)).to_field().mul_ground(Rational(1,2))
    return 16*avg(j*j),16*avg(j*b)

def replay(text):
    import json
    a=json.loads(text)
    if type(a) is not list or len(a)<2 or any(type(h) is not int for h in a):
        raise ValueError('invalid coefficient vector')
    if a[0]:
        raise ValueError('nonzero constant term')
    norm,sign=check(a)
    if norm<=0 or sign>=0:
        raise ValueError('not a strict witness')
    return norm,sign

if __name__=='__main__':
    import sys
    from pathlib import Path
    try:
        if len(sys.argv)!=2:
            raise ValueError('usage: python3 replay.py witness.json')
        print('Arcsine integrals:',*replay(Path(sys.argv[1]).read_text(encoding='utf-8')))
    except (ValueError,RecursionError,OSError) as e:
        print('REJECT:',e)
        sys.exit(1)
