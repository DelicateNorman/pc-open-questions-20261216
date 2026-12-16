"""Exact controls for the geometry, not for ergodicity. No sampling."""
from fractions import Fraction as F
from verify import K,exact
from sweep import sweep,irrational

def accept(table,computed):
    return (type(table) is tuple and len(table)==4 and
            all(isinstance(x,(K,F)) and x>=0 for x in table)
            and sum(table)==1 and all(x==y for x,y in zip(table,computed)))

def check():
    # At the extreme allowed shift, the 0-time comparison in the
    # backward experiment flips every symbol, including both cut points.
    p=(F(2,5),2,F(1,2))
    assert sweep(*p)==exact(*p)==(F(0),F(1,2),F(0),F(1,2))
    # If the first two kicks agree in sign, the net momentum shift
    # is +/- 2 alpha, not zero. A rational Fourier mode is invariant
    # under every kick iff its frequency times alpha is integral.
    for u,v in [(1,3),(2,5),(5,12)]:
        assert all((v*s*F(u,v))%1==0 for s in (-1,1))
        assert all((v*s*K(-1,1)).b!=0 for s in (-1,1))
    n,h=4,F(1,96)
    p=exact(K(-1,1),n,h)
    q=irrational(n,h)
    assert accept(p,q)
    r,s=p[1]+p[3],p[2]+p[3]
    bad=[(p[0],p[2],p[1],p[3]),(p[0],p[1],p[2]+p[3],F(0)),
         ((1-r)*(1-s),r*(1-s),s*(1-r),r*s),
         (p[0]+F(1,10**30),p[1],p[2],p[3]-F(1,10**30)),
         (p[0],p[1],p[2]),(p[0]+1,p[1],p[2],p[3]-1)]
    assert all(not accept(t,q) for t in bad)
    print('half-period offset:','passed')
    print('six false tables rejected; joint minus product:',p[3]-r*s)

if __name__=='__main__':
    check()
