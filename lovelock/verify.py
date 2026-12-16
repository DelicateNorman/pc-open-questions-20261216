"""Integer rank certificate for the last five-dimensional symbol case.
Python 3.12. No dependencies. The derivation of the rows is in README.md.
"""
from itertools import combinations_with_replacement as comb
from math import prod
from random import Random

# Each scalar product is in the first two or last three coordinates, on p,a,b.
PAIRS = [(h,i,j) for h in range(2) for i,j in comb(range(3),2)]
BASIS = [m for m in comb(PAIRS,3)
         if sorted(r for h,i,j in m for r in (i,j))==[0,0,1,1,1,2]]


def dot(u,v,h):
    ran = range(2) if h==0 else range(2,5)
    return sum(u[i]*v[i] for i in ran)


def add(x,y,t=1):
    return tuple(i+t*j for i,j in zip(x,y))


def values(p,a,b):
    v = (p,a,b)
    scalars = {key:dot(v[key[1]],v[key[2]],key[0]) for key in PAIRS}
    return [prod(scalars[k] for k in m) for m in BASIS]


def rows():
    rng = Random(568)
    def vector():
        return tuple(rng.randint(-3,3) for _ in range(5))
    for _ in range(16):
        p,a,b,v = (vector() for _ in range(4))
        # H is unchanged when b is replaced by b+a; H is linear in b.
        yield 'shear',values(p,a,a)
        a0 = a[:2]
        t = rng.choice((-2,-1,1,2))
        z = a0+tuple(t*x for x in p[2:])
        yield 'value',values(p,z,b)
        # Exact first derivative at z, by cubic interpolation.
        samples = [values(p,add(z,v,l),b) for l in (-2,-1,1,2)]
        yield 'slope',[i-8*j+8*k-l for i,j,k,l in zip(*samples)]


def rank(rows,prime):
    pivots = {}
    keep = []
    for number,row in enumerate(rows):
        v = [n%prime for n in row]
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in pivots:
                inv = pow(v[j],-1,prime)
                pivots[j] = [n*inv%prime for n in v]
                keep.append(number)
                break
            v = [(x-v[j]*y)%prime for x,y in zip(v,pivots[j])]
    return keep


def deficient_test():
    # At D=U, or U proportional to Z, this vanishes. It need not have zero slope.
    def candidate(Z,U,D):
        zz = dot(U,U,1)
        r = dot(Z,U,1)
        return r*(zz*dot(Z,D,1)-r*dot(U,D,1))
    Z,D = (0,0,1,0,0),(0,0,0,1,0)
    assert candidate(Z,Z,D)==0 and candidate(Z,add(Z,D),add(Z,D))==0
    vals = [candidate(Z,add(Z,D,l),D) for l in (-2,-1,1,2)]
    assert vals[0]-8*vals[1]+8*vals[2]-vals[3]==-12


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    matrix = list(rows())
    assert len(BASIS)==22
    for omitted,expected in [('slope',19),('shear',20),('none',22)]:
        pivots = rank([row for t,row in matrix if t!=omitted],1009)
        assert len(pivots)==expected
        print('omitting',omitted,'rank modulo 1009',len(pivots))
    assert pivots==list(range(22))
    deficient_test()
    print('nonzero-slope control rejected')
