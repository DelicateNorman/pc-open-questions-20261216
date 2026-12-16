"""Replay candidate partitions with independent exact determinant and log tests."""
from verify import steps
# The generator is only a certificate source. The replay trusts no cost or rounding.
D=10**9
A,B=D//5,11*D//5

def require(good):
    if not good:
        raise ValueError("invalid interval certificate")

def replay(n,m,rows):
    require(type(n)==type(m)==int and 64<=n<320 and 1<=m<2*n)
    k=n*n
    expected=A
    count=0
    for y,r,cost in rows:
        require(type(y)==type(cost)==int and 0<=cost<=2 and y==expected)
        # The matrix entries at y/D have denominator den.
        den=25*y*k*D
        off=(25*y*y-D*D)*k
        shift=2*off-25*y*(D+y)*k
        x=25*y*D*(n-m)**2+shift
        z=25*y*D*(n+m)**2+shift
        det=x*z-off**2
        neg=1 if det<0 else (0 if x+z>=0 else (1 if det==0 else 2))
        require(cost>=neg)
        count+=cost
        if r is None:
            require(not neg or y==B)
            expected=None
            continue
        require(type(r)==int and y<r<=B)
        # h = atanh(a/b) <= a/b + (a/b)^3/3 + (a/b)^5/5
        #             + (a/b)^7/7 + (a/b)^9/(9*(1-(a/b)^2)).
        a,b=r-y,2*D+r+y
        p,q=a*a,b*b
        hn=a*((315*q**3+105*p*q*q+63*p*p*q+45*p**3)*(q-p)+35*p**4)
        hd=315*b*q**3*(q-p)
        mul=k*(10000*hn)**2
        add=den*(31415*hd)**2   # pi > 3.1415
        xx,zz=x*mul+add,z*mul+add
        require(xx>=0 and zz>=0 and xx*zz>=(mul*off)**2)
        expected=r
    require(expected is None)
    # Also drop the full disk trace for low angular momenta only.
    return count+sum(5*j*j<6*k for j in (n+m,n-m))

def controls():
    bad=[[],[(A,None,0)],[(A,B,2),(B,None,2)],[(A,A,2)],
         [(A,B+1,2)],[(A+1,None,2)],[(A,None,2)],[(A,A+100,2)]]
    for seq in bad:
        try:
            replay(64,64,seq)
        except ValueError:
            continue
        raise AssertionError(seq)
    print('rejected',len(bad),'bad certificates',flush=True)

if __name__=='__main__':
    controls()
    worst=None
    blocks=0
    for n in range(64,320):
        count=0
        for m in range(1,2*n):
            count+=replay(n,m,steps(n,m))
            blocks+=1
        slack=5*n*(n-1)-3*n*n-10*count
        require(slack>0)
        if worst is None or slack<worst[0]:
            worst=slack,n
        if n==64:
            print('first degree: one-copy cost',count,flush=True)
    print('replayed',blocks,'blocks; minimum slack times five and degree',worst)
