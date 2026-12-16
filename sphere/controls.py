"""Check the bare conducting sphere (TE) and the insufficiency of the first moment."""
from fractions import Fraction
from math import factorial, prod


def hurwitz(p):
    # p[0] is the leading coefficient; leading Hurwitz minors have
    # signs equal to those of cumulative products of no-pivot LU pivots.
    n = len(p)-1
    a = [[Fraction(p[k]) if 0<=(k:=2*j+1-i)<=n else Fraction(0)
          for j in range(n)] for i in range(n)]
    for i in range(n):
        assert a[i][i]>0
        for j in range(i+1,n):
            r = a[j][i]/a[i][i]
            for l in range(i,n):
                a[j][l] -= r*a[i][l]


def bare(n):
    # H_n^(1)(1/z) has polynomial factor sum c_k (i z)^k.
    c = [Fraction(factorial(n+k),factorial(k)*factorial(n-k)*2**k) for k in range(n+1)]
    p = c[::-1]
    hurwitz(p)
    p = [x/p[0] for x in p]
    power = [n]
    for j in range(1,2*n+2):
        u = sum(p[k]*power[j-k] for k in range(1,min(n,j-1)+1))
        if j<=n:
            u += j*p[j]
        power.append(-u)
    # z=-i s, s a root of the stable polynomial.
    odd = [(-1)**(k+1)*power[2*k+1] for k in range(n+1)]
    assert odd[0]==1 and not any(odd[1:n])
    assert odd[n]==-Fraction(1,prod(range(1,2*n,2))**2)
    return odd[n]


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for n in range(1,11):
        print('bare TE, n =',n,'target moment',bare(n))
    # Symmetric pair (+/-1+i)/2 meets the first-moment budget but cannot
    # satisfy the required jet at n>=2. Compute (1+i)^j in Gaussian integers.
    re,im = 1,0
    odd = []
    for j in range(1,6):
        re,im = re-im,re+im
        if j%2:
            odd.append(Fraction(2*im,2**j))
    assert odd==[1,Fraction(1,2),-Fraction(1,4)] and odd[-1]<-Fraction(1,9)
    print('nonphysical pair: moments',odd,'ruled out by third moment')
