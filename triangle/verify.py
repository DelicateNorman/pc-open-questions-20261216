"""Enclose the proposed ODE expression only. Python 3.12, python-flint 0.9.0."""
from fractions import Fraction as Q
from functools import cache
from flint import arb, acb, ctx

def real(x):
    return arb(x.numerator) / x.denominator

def norm(z):
    return max(abs(a).upper() for a in z)

def series(d,z,b,start,regular,offset,N):
    # Y'=(T/z + A/(1-z) + b B/(1-bz))Y.
    # T=d*S0 on one triple. regular(P,Q) gives A*P+B*Q.
    if not (0<z<1 and 0<=b<1 and N>=1):
        raise ValueError("series arguments outside range")
    z,b = real(z),real(b)
    P = list(map(acb,start))
    R = [b*c for c in P]
    total = P[:]
    bound = norm(P)
    power = arb(1)
    for n in range(1,N+1):
        rhs = regular(P,R)
        new = [c/n for c in rhs]
        # Back-substitute in (n I - T) instead of forming a matrix inverse.
        new[offset+1] += d*new[offset+2]/n
        new[offset] += 2*d*new[offset+1]/n
        bound += norm(new)
        P = [a+c for a,c in zip(P,new)]
        R = [b*(a+c) for a,c in zip(R,new)]
        power *= z
        total = [a+power*c for a,c in zip(total,new)]
    gap = N+1-2*abs(d)
    M = 1+40*abs(d)
    if not gap>0 or not z*(1+M/gap)<1:
        raise ArithmeticError("tail not contracting; increase terms")
    err = (bound*power*z*M/gap)/(1-z*(1+M/gap))
    radius = arb(0,err.upper())
    return [a+acb(radius,radius) for a in total]


def ode(momenta,mu,terms=850,bits=320):
    """nu=i*mu. Negative mu is allowed for reflection tests."""
    if any(isinstance(x,float) for x in (*momenta,mu)):
        raise ValueError("use rationals, not binary floats")
    k = tuple(map(Q,momenta))
    mu = Q(mu)
    if len(k)!=3 or min(k)<=0 or 2*max(k)>=sum(k) or not mu:
        raise ValueError("strict triangle and nonzero mu required")
    with ctx.workprec(bits):
        d = acb(arb(1)/2,-real(mu))
        D = d*d*((1+d).polygamma(1)-(1-d).polygamma(1))
        alpha = d**3*(d.polygamma(2)+(1-d).polygamma(2))/2
        w0 = -(1+(arb.pi()*d/d.sin_pi())**4+D**2)/2
        @cache
        def vertex(x):
            def regular(P,R):
                a,b,c,_,one = P
                return [-2*d*a,d*a,d*(2*b+2*c+one),-a,acb(0)]
            a,b,c,H,_ = series(d,1-x,Q(0),[alpha,0,0,0,1],regular,0,terms)
            return a+D,b+arb(1)/2,c,H
        @cache
        def pair(xj,xk):
            # Expansion variable u=-Lambda_i; xj(u)=(1-xk)/(1-xk*u).
            Vk = vertex(xk)
            Ve = vertex(1-xk)
            edge = w0+2*d*(Vk[3]+Ve[3])
            # State: shifted moving vertex, shifted pair, fixed vertex, 1, D.
            initial = [Ve[0]-D,Ve[1]-arb(1)/2,Ve[2],edge,0,0,*Vk[:3],1,D]
            def regular(P,R):
                u,v,w,f,g,h,a,b,c,_,_ = P
                U,V,W,_,_,_,A,B,C,I,E = R
                # Pair source uses dlog(xj)=xk du/(1-xk*u) and
                # dlog(yj)=dlog(xj)-du/(1-u). Constant slots are propagated.
                return [
                    d*(-2*v+2*U+2*V),
                    d*(-w-U+W),
                    -d*(2*V+2*W+I),
                    2*d*(f+g+A-a-E),
                    d*(-f+h+2*(U+E+V+I/2-A-B+a+b)),
                    2*d*(-g-h-U-E-2*V-I+C+A+2*B-W-a-2*b+w),
                    *([acb(0)]*5)]
            z = (xj+xk-1)/(xj*xk)
            a,b,c,l,m,n,*_ = series(d,z,xk,initial,regular,3,terms)
            Vj = vertex(xj)
            if not all(s.overlaps(t) for s,t in zip((a+D,b+arb(1)/2,c),Vj)):
                raise ArithmeticError("independent vertex paths disagree")
            g = Vj[1]+Vk[1]-arb(1)/2
            return l,m+g,n-g-Vj[2]-Vk[2]
        energy = sum(k)
        X = [2*a/energy for a in k]
        h = list(map(real,(energy-2*a for a in k)))
        V = list(map(vertex,X))
        cyclic = [(0,1,2),(1,2,0),(2,0,1)]
        W = [pair(X[j],X[l]) for i,j,l in cyclic]
        total = acb(0)
        for i,j,l in cyclic:
            N = (V[j][1]+V[j][2]+V[l][1]+V[l][2]+W[i][2])/2-arb(1)/4
            M = -N-W[i][0]/2-W[i][1]
            F = -V[i][0]-2*(V[i][1]+V[i][2])-V[j][2]-V[l][2]-sum(W[j][1:])-sum(W[l][1:])
            total += 2*real(k[i])*(M/(h[j]*h[l])**2-N/(real(energy)*h[i])**2)+F/(real(energy)*h[j]*h[l])
        return total/d**2


if __name__=='__main__':
    for k in [(1,1,1),(1,'1.2','0.9')]:
        for mu in ['0.5',1,2]:
            a = ode(k,mu)
            print(k,mu,a.str(22),flush=True)
