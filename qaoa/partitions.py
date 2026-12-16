"""Second all-size check by set partitions and divided differences.
Does not import verify.py. Requires python-flint 0.9.0.
"""
from functools import cache
from math import comb
from flint import arb, ctx


def angles(q):
    def residual(t):
        a,r = (-t/2).exp(),(q*t-1).sqrt()
        return (q-1)*(a/r).atan()-(a*r).atan()
    if q==2:
        t = arb(1)
    else:
        left,right = arb(1),arb(q)
        assert residual(left)>0 and residual(right)<0
        for _ in range(140):
            mid = (left+right)/2
            val = residual(mid)
            if val<0:
                right = mid
            elif val>0:
                left = mid
            else:
                raise ArithmeticError('angle bracket')
        t = left.union(right)
    theta = (1/(q*t).sqrt()).asin()
    return t,theta


@cache
def blocks(q):
    # (number of blocks, number of odd blocks) -> labelled set partition count
    if not q:
        return {(0,0):1}
    out = {}
    for size in range(1,q+1):
        choices = comb(q-1,size-1)
        for (b,j),count in blocks(q-size).items():
            idx = (b+1,j+size%2)
            out[idx] = out.get(idx,0)+choices*count
    return out


class Check:
    def __init__(self,q):
        self.q = q
        self.t,theta = angles(q)
        a = (-self.t/2).exp()
        c,s = theta.cos(),theta.sin()
        phi = (a*s/c).atan()
        assert 0<q*phi<arb.pi()/2
        self.goal = (c/phi.cos())**q*(q*phi).sin()
        self.count = [0]*(q+1)
        C = [{} for _ in self.count]
        for (b,j),count in blocks(q).items():
            self.count[b] += count
            for d in range(1,j+1,2):
                C[b][d] = C[b].get(d,0)+count*comb(j,d)*c**(j-d)*s**d*(-1)**(d//2)
        self.C = C
        assert self.count[q]==1

    def point(self,n):
        q = self.q
        falling,total,mass = 1,arb(0),0
        for b in range(1,n+1):
            falling *= n-b+1
            mass += falling*self.count[b]
            for d,h in self.C[b].items():
                E = (-self.t*n*(n**q-(n-2*d)**q)/(4*q*n**q)).exp()
                total += falling*h*E
        assert mass==n**q and total<mass*self.goal

    def excess(self,w,zero):
        # Enclose (energy - limit)/(w * sqrt(t)/q), including its limit at zero.
        q = self.q
        E,D = {},{}
        for d in range(1,q+1,2):
            start = -self.t*d/2
            if zero:
                # dY=(Y(w)-Y(0))/w; binomial expansion of (1-2dw)^q.
                r = arb(0)
                for k in range(q,1,-1):
                    r = r*w+comb(q,k)*(-2*d)**k
                dY = self.t*r/(4*q)
                Y = start+w*dY
                D[d] = dY*start.union(Y).exp()
                E[d] = Y.exp()
            else:
                E[d] = (-self.t*(1-(1-2*d*w)**q)/(4*q*w)).exp()
                D[d] = (E[d]-start.exp())/w
        prod,total = arb(1),arb(0)
        for b in range(1,q):
            if b>1:
                prod *= 1-(b-1)*w
            excess = sum(h*E[d] for d,h in self.C[b].items())-self.count[b]*self.goal
            total += prod*w**(q-1-b)*excess
        prod *= 1-(q-1)*w
        total += prod*sum(h*D[d] for d,h in self.C[q].items())
        return total

    def cover(self,l,r,depth=0):
        if depth>=40:
            raise ArithmeticError('subdivision exhausted',self.q,l,r)
        if self.excess(l.union(r),l.is_zero())<0:
            return 1
        # Different grid from verify.py
        mid = (2*l+r)/3
        return self.cover(l,mid,depth+1)+self.cover(mid,r,depth+1)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with ctx.workprec(256):
        leaves = points = 0
        for q in range(2,33):
            cert = Check(q)
            for n in range(1,q):
                cert.point(n)
                points += 1
            leaves += cert.cover(arb(0),1/arb(q))
            if q%4==0:
                print('through q',q,'points',points,'intervals',leaves,flush=True)
