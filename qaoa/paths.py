"""Disorder-averaged energy enclosures for specified angles, not an optimizer.
Use integers, rational strings, fractions or Arb balls. Costs can grow rapidly.
"""
from fractions import Fraction
from itertools import product, combinations_with_replacement
from math import factorial, prod
from collections import Counter
from flint import acb, arb, ctx


def angle(x):
    if isinstance(x,arb):
        if not x.is_finite():
            raise ValueError('nonfinite angle')
        return x
    if isinstance(x,float):
        raise ValueError('specify exact angles or Arb intervals')
    a = Fraction(x)
    return arb(a.numerator)/a.denominator


def histories(beta):
    # Interleaved bra/ket spins. Both final spins are fixed to +1.
    trig = [(b.cos(),b.sin()) for b in beta]
    for a in product((1,-1),repeat=2*len(beta)):
        weight = acb(1)
        z = a+(1,1)
        for j,(c,s) in enumerate(trig):
            for i in (2*j,2*j+1):
                weight *= c if z[i]==z[i+2] else acb(0,(-1)**i*s)
        yield a,weight


def finite(q,n,gamma,beta):
    rows = list(histories(beta))
    phase = [h for g in gamma for h in (g,-g)]
    pairs = [(i,j,phase[i]*phase[j]) for i in range(len(phase)) for j in range(i)]
    diag = sum(g*g for g in gamma)
    Z,value = acb(0),acb(0)
    for idx in combinations_with_replacement(range(len(rows)),n):
        counts = list(Counter(idx).items())
        copies = factorial(n)//prod(factorial(m) for _,m in counts)
        weight = copies*prod(rows[t][1]**m for t,m in counts)
        fields = [(rows[t][0],m) for t,m in counts]
        V = diag+sum(h*(arb(sum(m*a[i]*a[j] for a,m in fields))/n)**q for i,j,h in pairs)
        obs = sum(g*(arb(sum(m*a[i] for a,m in fields))/n)**q for i,g in enumerate(phase))
        weight *= (-n*V/q).exp()
        Z += weight
        value += weight*obs
    if not Z.contains(1) or not value.real.contains(0):
        raise ArithmeticError('path identities failed')
    return -value.imag/q


def thermodynamic(q,gamma,beta):
    phase = []
    G = [[acb(1)]*2 for _ in range(2)]
    for layer,g in enumerate(gamma):
        phase.extend((g,-g))
        pairs = [(i,j,h*v*G[i][j]**(q-1)) for i,h in enumerate(phase)
                 for j,v in enumerate(phase[:i])]
        diag = sum(x*x for x in gamma[:layer+1])
        Z = acb(0)
        row = [acb(0) for _ in phase]
        for a,w in histories(beta[:layer+1]):
            w *= (-diag-sum(h*(a[i]*a[j]) for i,j,h in pairs)).exp()
            Z += w
            for i,x in enumerate(a):
                row[i] += w*x
        if not Z.contains(1):
            raise ArithmeticError('correlation normalization failed')
        G = [old+[z,z] for old,z in zip(G,row)]+[row+[acb(1),acb(1)]]*2
    value = sum(g*z**q for g,z in zip(phase,row))
    if not value.real.contains(0):
        raise ArithmeticError('expected imaginary readout')
    return -value.imag/q


def compare(q,n,gamma,beta,bits=192):
    if type(q)!=int or type(n)!=int or q<2 or n<1 or len(gamma)!=len(beta) or not gamma:
        raise ValueError('need q>=2, n>=1 and nonempty equal-length schedules')
    with ctx.workprec(bits):
        g,b = list(map(angle,gamma)),list(map(angle,beta))
        a,z = finite(q,n,g,b),thermodynamic(q,g,b)
        if not (a.is_finite() and z.is_finite()):
            raise ArithmeticError('nonfinite enclosure')
        return a,z,('above' if a>z else 'below' if a<z else 'inconclusive')
