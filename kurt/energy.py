"""Arb proof of the continuous product for explicitly specified Kurt-type pulses.
See reconstruction.md for conventions and all analytic estimates. No eigensolver.
"""
from flint import arb as A, acb as C, arb_poly as Poly, acb_poly as CP, ctx
from math import factorial
from functools import lru_cache

ctx.prec=200
pi=A.pi()
def check(ok,msg):
    if not ok: raise ValueError(msg)

# Physicists' polynomials, variable sqrt(pi) f after unitary dilation.
X=Poly([0,1])
H=[Poly([1]),2*X]
for n in range(1,16):
    H.append(2*X*H[n]-2*n*H[n-1])
table=['1','-0.0015','-0.000003','-2e-10','-2e-13']

def pulse(coeffs):
    P=sum(A(a)*H[4*i] for i,a in enumerate(coeffs))
    d=P.derivative()
    HP=P+2*X*d-d.derivative()
    return P,HP

mom=[A(1)]
for n in range(1,18): mom.append(mom[-1]*(2*n-1)/2)
def average(poly):
    return sum(m*poly[2*n] for n,m in enumerate(mom)).real

def overlap(P,HP,j,k):
    # Complete the square and integrate a polynomial against the standard Gaussian.
    L=CP([pi.sqrt()*C(j,k),1])
    R=CP([pi.sqrt()*C(-j,k),1])
    right=CP(P)(R)
    scale=(-pi*(j*j+k*k)).exp()
    return tuple(average(CP(Q)(L)*right)*scale for Q in (P,HP))

def lattice(P,HP):
    r={}; e={}
    n=overlap(P,HP,0,0)[0]
    check(n>0,'null seed')
    for j in range(6):
        for k in range(6):
            a,b=overlap(P,HP,j,k)
            mult=(1 if j==0 else 2)*(1 if k==0 else 2)
            r[j,k]=a*mult/n
            e[j,k]=b*mult/n
    check(r[0,0].contains(1),'normalization')
    r[0,0]=A(1)
    return r,e

@lru_cache(None)
def trig(M):
    return [([(2*pi*i*j/M).cos() for j in range(6)],
             [-j*(2*pi*i*j/M).sin() for j in range(6)]) for i in range(M//2+1)]

def mean(r,e,M,axis=None):
    # Even in each axis. The sine rows represent derivatives divided by 2*pi.
    mesh=trig(M)
    def weight(i): return 1 if i in (0,M//2) else 2
    def row(U,x): return [sum(x[j]*U[j,k] for j in range(6)) for k in range(6)]
    def dot(a,b): return sum(v*w for v,w in zip(a,b))
    s=A(0)
    for i,(c,d) in enumerate(mesh):
        R,E,T=row(r,c),row(e,c),row(r,d)
        for k,(y,z) in enumerate(mesh):
            u=dot(R,y)
            dg=((dot(T,y)/u)**2,(dot(R,z)/u)**2)
            s+=weight(i)*weight(k)*(dot(E,y)/u+pi*(sum(dg) if axis is None else dg[axis]))
    return s/M**2

def bound(coeffs,M=160):
    check(1<=len(coeffs)<=5 and type(M)==int and M>=16 and M%2==0,'scope')
    r,e=lattice(*pulse(coeffs))
    t=72*pi
    shell=48*5*33*12*(-t/2+256/t).exp()*t**16/factorial(16)
    check(2*shell<A('2e-19'),'tail')
    check(sum(map(abs,r.values()))-1<A('.19'),'Gram series')
    check(sum(map(abs,e.values()))<2,'energy series')
    for i in (0,1):
        check(sum(pair[i]*abs(v) for pair,v in r.items())<A('.1'),'derivative')
    # Truncation through degree K in (1-R) for both reciprocal powers.
    K=(M-1)//5-2
    q=A('.19')
    rem=q**(K+1)*(2/(1-q)+pi*A('.02')*((K+2)/(1-q)+q/(1-q)**2))
    err=2*rem+20*A('2e-19')
    check(err<A('1e-16'),'insufficient resolution')
    J=mean(r,e,M)+A(0,err.upper())
    return J,J/(4*pi)

if __name__=='__main__':
    for k in range(5):
        J,S=bound(table[:k+1])
        print('through',4*k,'J',J.str(17),'product',S.str(17))
        check(S>A('.0811986771'),'lower check')
        if k>=2: check(S<A('.081199'),'improvement')
    check(A('0.0811987454373188')<S<A('0.0811987454373190'),'full value')
