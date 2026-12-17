"""Independent lower certificate for the normalized symmetric Gaussian seed."""
from flint import arb,acb,ctx
ctx.prec=160
P=arb.pi()
def require(c):
    if not c:raise ValueError('comparison failed')
def c(j,k):return (-P*(j*j+k*k)).exp()
R={(j,k):c(j,k) for j in range(-2,3) for k in range(-2,3) if j or k}
require(2*24*c(3,0)<arb('3e-11'))
require(sum(R.values())+arb('3e-11')<arb('0.19'))
# Degree 8 truncation of (1+R)^(-1/2), where R is truncated to radius 2.
p={(0,0):arb(1)}
acc={}
b=arb(1)
for i in range(9):
    for j,v in p.items():acc[j]=acc.get(j,0)+b*v
    if i==8:break
    q={}
    for (j,k),w in R.items():
        for (l,m),v in p.items():
            q[j+l,k+m]=q.get((j+l,k+m),0)+w*v
    p=q
    b=-b*(2*i+1)/(2*i+2)
err=arb('0.19')**9/arb('0.81')+arb('3e-11')/(arb('0.81')**2)
require(err<arb('4e-7'))
print('norm error below 4e-7')
lb=arb(1)
for n in [4,8,12]:
    val=arb(0)
    for (j,k),w in acc.items():
        a=(2*P).sqrt()*acb(j,k)
        entry=acb(c(j,k))
        for m in range(1,n+1):entry=entry*a/arb(m).sqrt()
        val+=w*entry.real
    val+=arb(0,'4e-7')
    print('mode',n,val.str(10))
    lb+=2*n*val*val
print('partial energy',lb.str(10))
require(lb>arb('1.0234'))
print('PASS: symmetric normalized Gaussian J > 1.0234')
