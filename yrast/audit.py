"""Exact contact combinatorics and numerical tests of the joint limit coefficients."""
from itertools import product
from collections import Counter, defaultdict
from math import comb
import mpmath as m

# Unnormalised symmetric plane-wave coefficients depending on the occupation vector.
count=0
for n in range(2,8):
    groups=defaultdict(list)
    for row in product(range(-2,4),repeat=n):
        p=sum(row)
        if 0<=p<n:
            groups[p].append(row)
    for p,states in groups.items():
        low,full=Counter(),Counter()
        mass=dx=prediction=0
        for row in states:
            v=(sum(j**3 for j in row)+1)%7-3
            j,k,*rest=row
            key=(j+k,*rest)
            full[key]+=v
            if 0<=j<=1 and 0<=k<=1:low[key]+=v
            a,b=row.count(0),row.count(1)
            D=sum(j*(j-1) for j in row)
            assert abs((a+b)*(a+b-1)+2*a*b-n*(n-1)-2*p*(n-p))<=5*n*D
            mass+=v*v
            dx+=v*v*D
            prediction+=v*v*((a+b)*(a+b-1)+2*a*b)
            count+=1
        assert n*(n-1)*sum(v*v for v in low.values())==prediction
        assert n*sum((v-low[k])**2 for k,v in full.items())<=8*dx
        assert sum(v*v for v in low.values())<=2*mass
        # unitary shift on first particle between the two Fock vectors
        if p+1<n:
            hits=sum(row[0]==0 and min(row)>=0 and max(row)<=1 for row in states)
            assert hits**2*n*n==(n-p)*(p+1)*comb(n,p)*comb(n,p+1)
print('ordered configurations',count)

# Use arbitrary precision Legendre third kind instead of Carlson/Scipy evaluation.
m.mp.dps=70
for q in map(m.mpf,[12,60,300,1500]):
    L=2*m.pi/q
    worst=0
    lower=lambda x: 1-4*m.ellipk(x)*(m.ellipk(x)-m.ellipe(x))/L**2
    end=m.findroot(lower,(0,8/q**2))
    assert 0<end<8/q**2 and abs(lower(end))<m.mpf('1e-60')
    assert lower(m.mpf('.999999')*8/q**2)<0  # out-of-domain negative control
    for fraction in ['0','.001','.1','.7','.997','.999999']:
        param=end*m.mpf(fraction)
        K=m.ellipk(param)
        d=1+4*K*m.ellipe(param)/L**2
        a=d-(2*K/L)**2
        assert a>0
        b=a+param*(2*K/L)**2
        D=m.sqrt(a*b*d)
        u=2*D*m.ellippi(1-b/a,param)/(a*K)
        s=(u-2*D)/(2*q)
        assert -m.mpf('1e-60')<s<m.mpf('.5')
        diff=abs(q*(u-q)-2*(1-2*s))
        worst=max(worst,diff)
        assert diff<10/q**2
    print('q',q,'maximum sampled frequency error',m.nstr(worst,10))
# Independent time-domain Bessel transform.
for t in map(m.mpf,['0','.1','1','3','10']):
    a=2*m.quad(lambda s:m.sqrt(s*(1-s))*m.cos(2*(1-2*s)*t),[0,1])
    b=m.pi*m.besselj(1,2*t)/(4*t) if t else m.pi/4
    assert abs(a-b)<m.mpf('1e-58')
print('quadrature vs Bessel: 5 times')
