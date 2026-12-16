"""Second certificate: integer polynomial signs + periodic Bernoulli remainder.
Independent of verify.py. Requires python-flint 0.9.0.
"""
from fractions import Fraction as Q
from flint import fmpz_poly as P, arb, arb_series, ctx


def need(flag, why):
    if not flag:
        raise ArithmeticError(why)


def derivatives(x):
    z=arb_series([x,1])
    t=((1-z**2)/(1+z**2))**2
    f=t*(t-arb('0.7238'))
    return f,-z*f.derivative()


def infinite():
    ctx.prec=128
    ctx.cap=5
    total=sum(abs(2*f[2]) for f in derivatives(arb(1)))
    for j in range(512):
        # Entire cell [j/512, (j+1)/512].
        total+=sum(abs(6*f[3]) for f in derivatives(arb(2*j+1,1)/1024))/512
    need(total<180,'third derivatives')
    for f in derivatives(arb(1)):
        need(abs(f[1])<2,'endpoint slope')
    pi=arb.pi()
    integral=(32-9*pi)/12-arb('0.7238')*(2-pi/2)
    d=arb(2)/91
    err=d/6+180*d*d/48
    need(integral<0 and integral/d+err+arb('0.0021')<0,'tail')
    print("Tail from 91: combined variation <",total.upper().str(7),
          "upper with all prices",(integral/d+err+arb('0.0021')).str(7))

def sum_ratios(items):
    if len(items)==1:
        return items[0]
    j=len(items)//2
    a,b=sum_ratios(items[:j])
    c,d=sum_ratios(items[j:])
    return a*d+b*c,b*d


def negative(items,offset):
    p,q=sum_ratios(items)
    test=offset.denominator*p+5000*offset.numerator*q
    return all(v<0 for v in test.coeffs()) and test.degree()==q.degree()


def certify(L,R,d,n):
    # a=(L+R*x)/(d*(1+x)) on x>=0.
    X=P([L,R])
    Y=P([d,d])
    first=[]
    tail=[]
    for i in range(1,2*n,2):
        D=X**2+(i*Y)**2
        N=D-2*(i*Y)**2
        H=N**2*(5000*N**2-3619*D**2)
        first.append((H,D**4))
        if i>1:
            G=X*P([1,1])*(H.derivative()*D-4*H*D.derivative())
            tail.append((G,(R-L)*D**5))
    F=G=Q(0)
    for i,c,price in [(7,1250,Q(7,10)),(13,1250,Q(7,10)),
                      (9,4000,Q(1,2)),(17,4000,Q(1,4))]:
        if R<=i*d:
            continue
        lo=max(0,Q(L*L-(i*d)**2,L*L+(i*d)**2))
        hi=Q(R*R-(i*d)**2,R*R+(i*d)**2)
        F+=min(Q(1,c),price*hi**2)
        if price*lo**2<=Q(1,c):
            G+=2*price*hi
    s=Q(L-d,L+d)
    F-=min(Q(1,1250),Q(134456,384625)*max(0,s-Q(9,14))**2)
    F-=min(Q(1,4000),Q(4100625,13754572)*max(0,s-Q(32,45))**2)
    if negative(first,F) and (R<=6*d or negative(tail,G)):
        return 1
    need(d<2**18,f"unresolved {L}/{d}")
    return certify(2*L,L+R,2*d,n)+certify(L+R,2*R,2*d,n)


if __name__=='__main__':
    infinite()
    print("Polynomial intervals checked:",sum(
        certify(i,i+2,1,(i+1)//2) for i in range(3,91,2)))
