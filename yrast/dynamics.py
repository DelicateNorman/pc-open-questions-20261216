"""Time-dependent checks in healing units; diagnostics, not interval estimates."""
import mpmath as m
from finite import original, roots
m.mp.dps=80
tol=m.mpf('1e-34')
cases=pairs=0
bad=[0]*3
for n in [2,3,4,5,6,8]:
    for L in map(m.mpf,('.05','.5','5','20')):
        q=2*m.pi/L
        x=[roots(n,L,p) for p in range(n)]
        E=[sum(a*a for a in t) for t in x]
        W=[e-q*q*p-(n-1)-2*m.mpf(p)*(n-p)/n for p,e in enumerate(E)]
        f={(p,r):original(x[p],x[r],L)*L/n for p in range(n) for r in range(n) if p!=r}
        def direct(z,t):
            pos=L/2+z
            wave=[m.exp(1j*(q*p*pos-E[p]*t)) for p in range(n)]
            return 1+sum(wave[p]*wave[r].conjugate()*a for (p,r),a in f.items())/n
        def grouped(z,t,mid=True):
            return 1+2*sum((-1 if mid else 1)**(r-p)*a*m.cos((E[r]-E[p])*t-q*(r-p)*z)
                           for (p,r),a in f.items() if r>p)/n
        for (p,r),a in f.items():
            assert abs(a-f[r,p])<tol and abs(a)<=1+tol
            if p>=r:continue
            pairs+=1
            assert max(abs(x[p][j]-(q if j>=n-p else 0)) for j in range(n))<=3
            if p:
                assert abs(a-f[n-r,n-p])<tol
                assert abs(E[n-p]-E[p]-q*q*(n-2*p))<tol
            if r==p+1:
                assert a>0
                if q>=12:
                    assert abs(W[p+1]-W[p])<=1700/q**2
                    assert abs(a-m.sqrt((n-p)*(p+1))/n)<=24*m.sqrt(n)/q**2
        if q>=12:
            assert max(W)<=37*n/q**2
            h=12*m.sqrt(2)/q**2
            assert sum(abs(a) for (p,r),a in f.items() if abs(p-r)>=2)/n<=2*h*(m.sqrt(2)+h)
        for t in map(m.mpf,['0','.27','3.1']):
            for d in (0,L/7,-L/3):
                z=q*t+d
                v=direct(z,t)
                assert abs(v-grouped(z,t))<tol and v.real>=-tol
                diff=v-direct(q*t-d,t)
                endpoint=4*sum((-1)**r*f[0,r]*m.sin((E[r]-E[0]-q*q*r)*t)*m.sin(q*r*d)
                               for r in range(1,n))/n
                assert abs(diff-endpoint)<tol
                for i,e in enumerate([v-grouped(z,-t),v-grouped(z,t,False),diff]):
                    if abs(e)>m.mpf('1e-6'):bad[i]+=1
                cases+=1
        print(n,L,'R(0,0)',m.nstr(direct(0,0).real,10),'max abs W',m.nstr(max(map(abs,W)),6))
assert min(bad)>0
print('pairs',pairs,'space-time points',cases,'detected wrong time, missing midpoint, dropped endpoint:',bad)
