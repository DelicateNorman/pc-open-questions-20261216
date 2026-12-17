"""Compare exact Hill discriminants to the string formula. Standard library."""
from fractions import Fraction as Q
from math import factorial
from random import Random


def matmul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)]
            for i in range(2)]


def trace(cells):
    # transfer to the right of -f'' = lambda w f on data (f,f')
    T=[[[1,0],[0,1]]]+[[[0,0],[0,0]] for i in range(3)]
    for h,w in cells:
        layer=[]
        for k in range(4):
            c=(-w)**k*h**(2*k)/factorial(2*k)
            layer.append([[c,h*c/(2*k+1)],[2*k*c/h,c]])
        terms=[]
        for i in range(4):
            prod=[matmul(layer[j],T[i-j]) for j in range(i+1)]
            terms.append([[sum(A[a][b] for A in prod) for b in range(2)]
                          for a in range(2)])
        T=terms
    z,a,b,c=[A[0][0]+A[1][1] for A in T]
    if (z,a)!=(2,-1):
        raise ArithmeticError("normalization")
    r1=b-Q(1,12)
    r2=Q(1,360)+2*b*r1+c
    return r1,r2


def mean(h,coeff):
    return sum(c*h**(i+1)/(i+1) for i,c in enumerate(coeff))


def second(h,coeff):
    return sum(a*b*h**(i+j+1)/(i+j+1)
               for i,a in enumerate(coeff) for j,b in enumerate(coeff))


def corrector(cells):
    p=-sum((1-w)*h*(1-x-h/2)
           for (h,w),x in zip(cells,[sum(u for u,_ in cells[:i])
                                     for i in range(len(cells))]))
    start=p
    parts=[]
    v=0
    for h,w in cells:
        parts.append((h,w,[v,p,(1-w)/2]))
        v,p=v+p*h+(1-w)*h*h/2,p+(1-w)*h
    if v or p!=start:
        raise ArithmeticError("nonperiodic")
    center=sum(mean(h,C) for h,w,C in parts)
    A=B=C0=0
    for h,w,c in parts:
        c[0]-=center
        A+=second(h,[c[1],1-w])
        B+=second(h,c)
        C0+=w*second(h,c)
    return -A,2*A*A-3*B-C0


def layers(h,m):
    return [(Q(a,sum(h)),Q(b*sum(h),sum(m)*a)) for a,b in zip(h,m)]


if __name__=='__main__':
    rng=Random(25594)
    count=0
    for n in range(1,13):
        for _ in range(32):
            cells=layers([rng.randrange(1,101) for _ in range(n)],
                         [rng.randrange(1,101) for _ in range(n)])
            r1,r2=trace(cells)
            if (r1,r2)!=corrector(cells):
                raise ArithmeticError("trace and corrector")
            if r1>0 or r2>Q(2,5)*r1*r1 or ((r2==Q(2,5)*r1*r1)!=(r1==0)):
                raise ArithmeticError("inequality")
            count+=1
    print("exact layer stacks through 12 layers:",count)
    for n in [2,3,6,10]:
        for d in [100,100000]:
            cells=layers([1,d]*n,[d,1]*n)
            r1,r2=trace(cells)
            if (r1,r2)!=corrector(cells):
                raise ArithmeticError("high contrast")
            print(n,d,float(-r1),float(r2/(r1*r1)))
