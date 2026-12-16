"""Independent entropy check: enumerated observations vs latent sign counts."""
from itertools import product
from math import comb,prod
from fractions import Fraction as Q
from flint import arb,ctx
ctx.prec=150


def mass(u):
    return arb(u.numerator)/u.denominator


def H(x,y):
    a,b=mass(x),mass(y)
    return a*((a+b)/a).log()+b*((a+b)/b).log()


def posterior(p,n):
    return sum(comb(n,k)*H(p**k*(1-p)**(n-k),p**(n-k)*(1-p)**k)
               for k in range(n+1))/2


def words(p,n):
    q={}
    for z in product((0,1),repeat=n):
        w=tuple(i^j for i,j in zip(z,z[1:]))
        q.setdefault(w,[Q(0),Q(0)])[z[0]]+=prod(p if t else 1-p for t in z)
    return sum(H(x,y) for x,y in q.values())


if __name__=="__main__":
    for p in [Q(3,4),Q(11,20),Q(101,200)]:
        for n in range(1,12):
            u=posterior(p,n)
            v=words(p,n)
            if not u.overlaps(v) or not abs(u-v)<arb("1e-36"):
                raise ValueError("inconsistent posterior")
        n=100
        u=posterior(p,n)
        lb=comb(n,n//2)*mass((p*(1-p))**(n//2))*arb(2).log()
        if not u>lb:
            raise ValueError("lower bound failed")
        print("p",p,"length 99, entropy",u.str(9),"balanced lower bound",lb.str(9))
