"""Exact first-separation areas by clipping orbit polygons over Q(sqrt(2)).
Python 3.12, standard library. This checks geometry, not ergodicity.
"""
from fractions import Fraction as F
from collections import defaultdict
from functools import total_ordering
from math import isqrt

@total_ordering
class K:
    def __init__(self,a,b=0):
        self.a,self.b=F(a),F(b)
    def __add__(self,y):
        if isinstance(y,K):
            return K(self.a+y.a,self.b+y.b)
        return K(self.a+y,self.b)
    __radd__=__add__
    def __neg__(self):
        return K(-self.a,-self.b)
    def __sub__(self,y):
        return self+(-y)
    def __rsub__(self,y):
        return y+(-self)
    def __mul__(self,y):
        if isinstance(y,K):
            return K(self.a*y.a+2*self.b*y.b,self.b*y.a+self.a*y.b)
        return K(self.a*y,self.b*y)
    __rmul__=__mul__
    def __truediv__(self,y):
        if isinstance(y,K):
            return (self*K(y.a,-y.b))/(y.a*y.a-2*y.b*y.b)
        return K(self.a/y,self.b/y)
    def __eq__(self,y):
        v=self-y
        return not (v.a or v.b)
    def __lt__(self,y):
        v=self-y
        a,b=v.a,v.b
        if a*b>=0:
            return a<0 or b<0
        return (a*a>2*b*b)==(a<0)
    def __floor__(self):
        a,b=self.a,self.b
        u=isqrt(2*abs(b.numerator)**2)//b.denominator
        guess=a.numerator//a.denominator+(u if b>=0 else -u)
        return guess+int(self>=guess+1)-int(self<guess)
    def __repr__(self):
        return f'{self.a}+({self.b})sqrt2'

def clip(poly,r,cut,above):
    # Half-plane q+r*p >= cut (or <= cut)
    out=[]
    for A,B in zip(poly,poly[1:]+poly[:1]):
        a=A[0]+r*A[1]-cut
        b=B[0]+r*B[1]-cut
        if (a>=0 if above else a<=0):
            out.append(A)
        if a*b<0:
            t=a/(a-b)
            out.append(tuple(u+t*(v-u) for u,v in zip(A,B)))
    return out

def area(poly):
    return sum((x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1])),F(0))/2

def exact(alpha,n,h):
    from math import floor
    assert isinstance(alpha,(F,K)) and isinstance(h,F)
    assert 0<h<=F(1,2) and n>0
    unit=[(F(i),F(j)) for i,j in ((0,0),(1,0),(1,1),(0,1))]
    cells=[(unit,0,0,False,False)]
    for r in range(2*n):
        new=[]
        width=h*min(r,2*n-r)/n
        for poly,w,s,early,late in cells:
            # The initial point is T^(-n) z. q_r=q+r*p+alpha*w mod 1.
            d=alpha*w
            z=[floor(2*(u+r*v+d)) for u,v in poly]
            for j in range(min(z),max(z)+1):
                l,t=F(j,2)-d,F(j+1,2)-d
                sign=1-2*(j%2)
                for a,b,hit in ((l,t-width,False),(t-width,t,True)):
                    if a==b:
                        continue
                    part=clip(clip(poly,r,a,True),r,b,False)
                    if len(part)>=3 and area(part)>0:
                        new.append((part,w+s+sign,s+sign,early or (hit and r<n),
                                    late or (hit and r>=n)))
        cells=new
    tab=defaultdict(lambda:F(0))
    for poly,w,s,early,late in cells:
        tab[early,late]+=area(poly)
    assert sum(tab.values())==1
    u=tab[True,True]
    assert u+tab[True,False]<=h*(n-1)
    assert u+tab[False,True]<=h*(n+1)
    assert u<=2*n**4*h*h
    return tuple(tab[i,j] for i in (False,True) for j in (False,True))

rational=[(F(0),2,F(1,128)),(F(1,2),2,F(1,64)),(F(3,11),2,F(1,88)),
          (F(1,3),4,F(1,48)),(F(5,12),4,F(1,96))]
if __name__=='__main__':
    for params in rational+[(K(-1,1),2,F(1,128)),(K(-1,1),4,F(1,96))]:
        print(params,exact(*params),flush=True)
