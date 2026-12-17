"""Short separate floor certificate: no displacement recursion, no matrix eigensolver."""
from flint import arb as A, acb as C, arb_poly as Poly, acb_poly as CP, ctx
from math import factorial
from itertools import product

ctx.prec=224
pi=A.pi()
target=A('1.0200')
# Scale millionths and trial directions; rounded from the proposal, unlike its potential.
rows=[
(0,      [10000,0,-407,0,-206,0,-37,0,-11,0,5]),
(40965,  [10000,-88,-407,34,-206,13,-37,3,-11,0,5]),
(92170,  [10000,-198,-404,76,-210,30,-39,8,-11,1,5]),
(138255, [10000,-297,-400,115,-216,45,-41,12,-12,1,5]),
(207382, [10000,-446,-391,173,-230,70,-47,19,-14,2,5]),
(311073, [10000,-672,-370,262,-262,112,-62,31,-20,4,5]),
(466609, [10000,-1014,-327,407,-342,196,-102,59,-35,11,3]),
(600000, [10000,-1309,-287,556,-459,307,-169,104,-62,24,0])]
def check(ok,msg):
    if not ok: raise ValueError(msg)

x=Poly([0,1])
def basis(n):
    return sum((-1)**a*factorial(n)//(factorial(a)*factorial(n-2*a))*(2*x)**(n-2*a)
               for a in range(n//2+1))*A(2**n*factorial(n)).rsqrt()
basis_list=[basis(n) for n in range(0,21,2)]

def integral(poly):
    return sum(poly[2*i]*(A(factorial(2*i))/(4**i*factorial(i))) for i in range(23))

def value(node,coeff):
    s=A(node)/10**6
    v=sum(c*b for c,b in zip(coeff,basis_list))
    y=(1-s)*(v+2*x*v.derivative()-v.derivative().derivative())+2*s*x*x*v
    norm=integral(v*v)
    check(norm.contains(sum(c*c for c in coeff)) and norm>0,'normalization')
    # V = (.47-.85s) B10 + (.47+.85s) B01 + .11 B11 - .012(B20+B02)
    V={}
    for a,b,c in [(1,0,47-85*s),(0,1,47+85*s),(1,1,11),(2,0,A('-1.2')),(0,2,A('-1.2'))]:
        for i,j in product((a,-a),(b,-b)):
            V[i,j]=V.get((i,j),0)+A(c)/400
    check(sum(map(abs,V.values()))<A('1.2'),'potential')
    W={}
    for (i,j),a in V.items():
        for (k,l),b in V.items():
            z=(i+k,j+l)
            W[z]=W.get(z,0)+a*b
    def pairing(f,g,a,b):
        p=CP(f)(CP([pi.sqrt()*C(a,b),1]))
        q=CP(g)(CP([pi.sqrt()*C(-a,b),1]))
        return integral(p*q)*(-pi*(a*a+b*b)).exp()
    def form(f,g,D):
        u=sum(c*pairing(f,g,i,j) for (i,j),c in D.items())
        check(u.imag.contains(0),'imaginary part')
        return u.real
    mu=(integral(v*y)+form(v,v,V))/norm
    variance=(integral(y*y)+2*form(y,v,V)+form(v,v,W))/norm-mu**2
    gap=5*(1-s*s).sqrt()-A('1.2')-mu
    check(gap>0 and variance>=0,'gap or variance')
    return s,mu-variance/gap

def verify(data):
    check(data[0][0]==0 and data[-1][0]==600000,'missing endpoints')
    results=[value(n,c) for n,c in data]
    for (s,a),(t,b) in zip(results,results[1:]):
        check(t>s,'ordering')
        m=(s+t)/2
        margins=[l-target*(1-m*k)/(1-m*m).sqrt() for k,l in [(s,a),(t,b)]]
        print(s.str(6),t.str(6),'endpoint slacks',*(v.str(9) for v in margins))
        check(all(v>0 for v in margins),'tangent')
    check(1+(-pi).exp()>target>4*pi*A('.08115'),'outer scales or rounding')
    print('PASS: 4 pi * 0.08115 < 1.0200 < inf J')
if __name__=='__main__': verify(rows)
