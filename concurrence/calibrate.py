"""Independent controls for the purity and cross-pair tests."""
import json
from pathlib import Path
from fractions import Fraction as F
import mpmath as mp
from verify import check,measures,parse,separates

sample=json.loads(Path(__file__).with_name('five.json').read_text())

def purity(x):
    return F(1,4)+(1-x)*(6-2*x-x*x)/(2*(2+x*x)**2)

def U(x):
    return 2*x*(2+x)**2/(2+x*x)**2

def controls():
    m,n,v,b,d=parse(sample)
    P,cs=measures(m,n,v,b)
    assert P==F(13,25) and len(cs)==6 and all(a<=F(2,5)<=z for a,z in cs)
    assert not check(sample)[0]
    for x in (F(3,10),F(1,2),F(3,4)):
        assert not separates(2,purity(x),U(x),11)[0]
        assert separates(2,purity(x),U(x)+F(1,50),11)[0]
    l,h=F(0),F(1)
    for _ in range(50):
        x=(l+h)/2
        if purity(x)>F(1,2):
            l=x
        else:
            h=x
    ok,count=separates(2,F(1,2),F(6,5),11)
    assert ok and F(119,100)<U(l)<U(h)<F(6,5)
    print('P=1/2: 1.19 < closed-form U2 < 1.20; boxes for strict upper bound:',count)
    print('three exact boundaries not excluded; each boundary + 1/50 excluded')
    # Product and m Bell pairs with an unused qubit. Include repeated zero roots.
    for m in (2,3):
        for entangled in (False,True):
            terms=[]
            for i in range(2**m if entangled else 1):
                s=format(i,'0'+str(m)+'b')
                terms.append([s+s+'0',1,0])
            doc=dict(sample,m=m,n=m+1,terms=terms)
            blocked,p,y,_=check(doc)
            assert (blocked,p,y)==(False,F(1,len(terms)),m if entangled else 0)
    for bad in (dict(sample,m=4),dict(sample,terms=[]),
                dict(sample,terms=sample['terms']*2),dict(sample,terms=[['00000',0,0]]),
                dict(sample,terms=[['00000',1.0,0]]),dict(sample,bits=0)):
        try:
            check(bad)
        except ValueError:
            continue
        raise AssertionError('accepted bad certificate')
    print('five-qubit W, 4 endpoints and 6 malformed controls checked')

def crosscheck():
    # Independent route: SVD of coefficient array for purity, and of
    # the symmetric spin-flip overlap matrix on the environment for C.
    mp.mp.dps=85
    def f(x):
        return mp.mpf(x.numerator)/x.denominator
    Y=mp.matrix([[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]])
    checks=0
    for m,n in ((2,3),(3,3)):
        for seed in range(3):
            terms=[]
            for k in range(1<<(m+n)):
                r=(17*k+5*seed)%11-5
                s=(k*k+seed*k)%7-3
                if k.bit_count()==1:
                    r+=45
                if r or s:
                    terms.append([format(k,'0'+str(m+n)+'b'),r,s])
            doc=dict(sample,m=m,n=n,terms=terms)
            _,_,v,b,_=parse(doc)
            P,cs=measures(m,n,v,b)
            a=mp.matrix(2**m,2**n)
            for t,r,s in terms:
                a[int(t[:m],2),int(t[m:],2)]=mp.mpc(r,s)
            a=a/mp.norm(a)
            sv=mp.svd(a,compute_uv=False)
            assert abs(mp.fsum(x**4 for x in sv)-f(P))<mp.mpf('1e-70')
            for i in range(m):
                for j in range(n):
                    B=mp.matrix(4,2**(m+n-2))
                    for x in range(a.rows):
                        for y in range(a.cols):
                            # Select the requested (MSB-first) bits by masks.
                            u,w=m-1-i,n-1-j
                            idx=2*((x>>u)&1)+((y>>w)&1)
                            rest_x=((x>>(u+1))<<u)+(x%(1<<u))
                            rest_y=((y>>(w+1))<<w)+(y%(1<<w))
                            B[idx,(rest_x<<(n-1))+rest_y]=a[x,y]
                    sigma=mp.svd(B.T*Y*B,compute_uv=False)
                    c=max(0,2*sigma[0]-mp.fsum(sigma))
                    low,high=cs[i*n+j]
                    assert f(low)-mp.mpf('1e-70') <= c <= f(high)+mp.mpf('1e-70')
                    checks+=1
    print('85-digit SVD agrees on 6 purities and',checks,'pair concurrences')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    controls()
    crosscheck()
