"""Pure ordered q-spin glass, depth one. Requires python-flint 0.9.0."""
from math import comb
from flint import acb, arb, ctx

def optimum(q):
    # Solve for h=2*q*phi/pi in (0,1), not for angles on a search grid.
    def data(h):
        phi = arb.pi()*h/(2*q)
        x,y = phi.tan(),((q-1)*phi).tan()
        return x,y,(1+y/x)/q
    l,r = arb(0),arb(1)
    for _ in range(112):
        mid = (l+r)/2
        x,y,t = data(mid)
        sign = (x*y).log()+t
        if sign>0:
            r = mid
        elif sign<0:
            l = mid
        else:
            raise ArithmeticError('increase precision')
    assert 0<l and r<1
    x,y,t = data(l.union(r))
    s = (1/(q*t)).sqrt()
    c = (1-s*s).sqrt()
    a = (-t/2).exp()
    z = acb(c,a*s)
    v = t.sqrt()/q*(z**q).imag
    lead = v*(q*(q-1)*s*s)/(2*(c*c+a*a*s*s))*((t-1/arb(q))*(1-(q-1)*a*a)-1)
    assert v>0 and lead<0
    return t,c,s,v,lead


class Certificate:
    def __init__(self,q):
        self.q = q
        self.t,c,s,self.limit,self.lead = optimum(q)
        cp,sp = [c**j for j in range(q+1)],[s**j for j in range(q+1)]
        self.rows = {j:[(d,comb(j,d)*cp[j-d]*sp[d]*(-1)**(d//2))
                        for d in range(1,j+1,2)] for j in range(q%2,q+1,2)}

    def evaluate(self,w,maximum,derivative=False):
        # Odd-site occupancy probabilities and optionally their derivatives.
        q = self.q
        P,H = [arb(1)],[arb(0)]
        for m in range(1,q+1):
            size = min(m,maximum)+1
            new,grad = [arb(0)]*size,[arb(0)]*size
            for j in range((m-1)%2,len(P),2):
                down = j*w
                if j<maximum:
                    new[j+1] += (1-down)*P[j]
                    if derivative:
                        grad[j+1] += (1-down)*H[j]-j*P[j]
                if j:
                    new[j-1] += down*P[j]
                    if derivative:
                        grad[j-1] += down*H[j]+j*P[j]
            P,H = new,grad
        assert sum(P).contains(1)
        # A geometric sum removes the singularity at w=0.
        E,F = {},{}
        for d in range(1,maximum+1,2):
            u = 1-2*d*w
            if derivative:
                G,L = arb(1),arb(0)
                for _ in range(1,q):
                    G,L = 1+u*G,G+u*L
                E[d] = (-self.t*d*G/(2*q)).exp()
                F[d] = E[d]*self.t*d*d*L/q
            else:
                E[d] = (-self.t*(1-u**q)/(4*q*w)).exp()
        value = arb(0)
        for j in range(q%2,maximum+1,2):
            z = sum(coef*E[d] for d,coef in self.rows[j])
            if derivative:
                value += H[j]*z + P[j]*sum(coef*F[d] for d,coef in self.rows[j])
            else:
                value += P[j]*z
        return self.t.sqrt()*value/q

    def continuous(self,lo,hi,depth=0):
        # Cover [0,1/q] by strict pointwise tests, using the derivative at the left end.
        if depth>=32:
            raise ArithmeticError("uncertified interval",self.q,lo,hi)
        w = lo.union(hi)
        if lo.is_zero():
            if self.evaluate(w,self.q,True)<0:
                return 1
        elif self.evaluate(w,self.q)<self.limit:
            return 1
        mid = (lo+hi)/2
        return self.continuous(lo,mid,depth+1)+self.continuous(mid,hi,depth+1)

    def run(self):
        q = self.q
        assert self.evaluate(arb(0),q,True).overlaps(self.lead)
        for n in range(1,q):
            if not self.evaluate(1/arb(n),n)<self.limit:
                raise ArithmeticError("uncertified point",q,n)
        leaves = self.continuous(arb(0),1/arb(q))
        print('q',q,'limit',self.limit.str(10),'c1',self.lead.str(10),
              'points',q-1,'intervals',leaves,flush=True)
        return leaves


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    with ctx.workprec(208):
        print('total intervals',sum(Certificate(q).run() for q in range(2,33)))
