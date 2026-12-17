"""Check the adjacent phase independently using the two-body contact problem."""
import mpmath as m
from finite import roots, original
m.mp.dps=70
for L in map(m.mpf,['.3','.7','1','5','20','80']):
    c=L/2
    # r=x2-x1 in [0,L], relative mode u=cos(kr)+c/(2k) sin(kr).
    # u is even or odd about L/2 according to total momentum label p=0 or p=1.
    vec=[]
    for p in range(2):
        eq=lambda z: z*L/2-m.atan(c/(2*z))-p*m.pi/2
        k=m.findroot(eq,((p+m.mpf('.001'))*m.pi/L,(p+1)*m.pi/L),solver='bisect',maxsteps=350)
        def f(r,k=k):
            return m.cos(k*r)+c*m.sin(k*r)/(2*k)
        norm=m.sqrt(L*m.quad(lambda r:f(r)**2,[0,L]))
        vec.append(lambda r,f=f,norm=norm:f(r)/norm)
    val=2*m.quad(lambda r:m.exp(-1j*m.pi*r/L)*vec[0](r)*vec[1](r),[0,L])
    det=original(roots(2,L,0),roots(2,L,1),L)
    print('L',L,'normalized overlap',m.nstr(val.real*L/2,16),'abs error',m.nstr(abs(val-det),5))
    assert abs(val-det)<m.mpf('1e-42') and val.real>0
