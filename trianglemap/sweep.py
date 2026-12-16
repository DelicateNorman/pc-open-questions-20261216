"""Independent exact sweep in terminal coordinates. Python 3.12."""
from fractions import Fraction as F
from math import isqrt,lcm
from verify import K,exact,rational

def sweep(alpha,n,h):
    t=h/n
    L=lcm(*range(1,2*n-1))
    Q=L*lcm(alpha.denominator,t.denominator,2)
    # On the unit square each possible wall has q = d - k*p (mod 1).
    walls=set()
    for k in range(1-n,n):
        bound=k*(k+1)//2
        for w in range(-bound,bound+1,2):
            for jump in (0,F(1,2)):
                for shift in (0,(n-abs(k))*t):
                    d=(jump-alpha*w-shift)%1*Q
                    assert d.denominator==1
                    walls.add((k,int(d)))
    cuts={0,Q}
    for i,u in walls:
        for j,v in walls:
            if i>=j:
                continue
            assert (v-u)%(j-i)==0 and Q%(j-i)==0
            for k in range(j-i):
                cuts.add(((v-u+k*Q)//(j-i))%Q)
    cuts=sorted(cuts)

    # Work at denominator 4Q for the interior sample. Compare actual
    # symbolic words instead of deciding failure from the cut distances.
    D=4*Q
    kick=int(alpha*D)
    change=int(t*D)
    def run(q,p,reverse):
        word=0
        for _ in range(n):
            if reverse:
                q=(q-p)%D
            plus=2*q<D
            word=word*2+plus
            delta=kick if plus else -kick
            if reverse:
                p=(p-delta)%D
            else:
                p=(p+delta)%D
                q=(q+p)%D
        return q,p,word

    bins=[0]*4
    for l,r in zip(cuts,cuts[1:]):
        p=l+r  # denominator 2Q
        values=sorted({(2*d-k*p)%(2*Q) for k,d in walls}|{0,2*Q})
        for a,b in zip(values,values[1:]):
            x,y=a+b,2*p   # denominator 4Q
            u,v,_=run(x,y,True)
            X,Y,orig=run(u,v,False)
            q1,p1,w1=run(u,(v+change)%D,False)
            assert (X,Y)==(x,y)
            first=w1!=orig
            if not first:
                assert (q1,p1)==((x+n*change)%D,(y+change)%D)
            u,v,_=run(x,y,False)
            X,Y,orig=run(u,v,True)
            q1,p1,w1=run(u,(v-change)%D,True)
            assert (X,Y)==(x,y)
            second=w1!=orig
            if not second:
                assert (q1,p1)==((x+n*change)%D,(y-change)%D)
            bins[2*first+second]+=(b-a)*(r-l)
    assert sum(bins)==2*Q**2
    return tuple(F(a,2*Q**2) for a in bins)

def irrational(n,h):
    # In a sufficiently short interval about sqrt(2)-1 no wall crossing
    # can change order. See README for the norm bound and interpolation.
    P=lcm(2,(h/n).denominator)*lcm(*range(1,2*n-1))
    H=2*n*(n-1)*P
    scale=10**16
    assert 2*H*(1+3*H)<scale
    x=F(isqrt(2*scale**2)-scale,scale)
    d=F(1,scale)
    assert (1+x)**2<2<(1+x+d)**2
    data=[sweep(x+j*d,n,h) for j in range(3)]
    result=[]
    for a,b,c in zip(*data):
        z=(c-2*b+a)/(2*d*d)
        v=(b-a)/d-z*d
        # a+v*(alpha-x)+z*(alpha-x)^2
        r=1+x
        result.append(K(a-v*r+z*(2+r*r),v-2*z*r))
    return tuple(result)

if __name__=='__main__':
    for params in rational:
        tab=sweep(*params)
        assert tab==exact(*params)
        print('rational match',params,'joint',tab[-1],flush=True)
    for n,h in ((2,F(1,128)),(4,F(1,96))):
        tab=irrational(n,h)
        assert tab==exact(K(-1,1),n,h)
        print('quadratic match',n,h,'joint',tab[-1],flush=True)
