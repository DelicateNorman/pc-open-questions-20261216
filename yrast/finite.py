"""Independent finite-N implementations of the density form factors.
Units: circumference L=Lambda, coupling c=Lambda/N, density N/L. Diagnostic only."""
from itertools import product
import mpmath as mp

def roots(n,L,p):
    c=L/n
    T=[mp.pi*(2*j-n+1+2*(j>=n-p)) for j in range(n)]
    x=mp.matrix([a/L for a in T])
    def eq(x):
        return mp.matrix([L*a+sum(2*mp.atan((a-b)/c) for b in x)-t for a,t in zip(x,T)])
    for _ in range(180):
        e=eq(x)
        if mp.norm(e,mp.inf)<mp.sqrt(mp.eps)**1.6:break
        d=mp.lu_solve(gaudin(x,L),e)
        h=mp.mpf(1)
        while mp.norm(eq(x-h*d))>=mp.norm(e):h/=2
        x-=h*d
    assert mp.norm(eq(x),mp.inf)<mp.eps**.7 and all(x[i]<x[i+1] for i in range(n-1))
    return list(x)

def gaudin(x,L):
    c=L/len(x)
    M=mp.matrix([[2*c/(c*c+(a-b)**2) for b in x] for a in x])
    return mp.diag([L+sum(M[i,j] for j in range(len(x))) for i in range(len(x))])-M

def residue(x,y):
    return [mp.fprod(b-a for b in y)/mp.fprod(b-a for b in x if b!=a) for a in x]

def original(x,y,L):
    n=len(x)
    c=L/n
    K=lambda a:2*c/(a*a+c*c)
    d=residue(x,y)
    det=mp.matrix(n-1)
    for i in range(n-1):
        for j in range(n-1):
            det[i,j]=d[i]*(K(x[i]-x[j])-K(x[-1]-x[j]))
        det[i,i]+=2*mp.im(mp.fprod((b-x[i]+1j*c)/(a-x[i]+1j*c) for a,b in zip(x,y)))
    pre=(-1)**(n*(n+1)//2)*(sum(x)-sum(y))/mp.fprod(b-a for b in y for a in x)
    for i in range(n):
        for j in range(i):
            a,b=x[i]-x[j],y[i]-y[j]
            pre*=a*b*mp.sqrt(K(b)/K(a))
    return pre*mp.det(det)/mp.sqrt(mp.det(gaudin(x,L))*mp.det(gaudin(y,L)))

def tree(x,y,L,enumerate_trees=False):
    n=len(x)
    c=L/n
    d=residue(x,y)
    K=lambda i,j:2*c/((x[i]-x[j])**2+c*c)
    if enumerate_trees:
        total=mp.mpf(0)
        for seq in product(range(n),repeat=n-2):
            alive=set(range(n))
            term=mp.mpf(1)
            for m,j in enumerate(seq):
                k=min(alive.difference(seq[m:]))
                alive.remove(k)
                term*=d[j]*K(k,j)
            total+=term*K(*alive)
    else:
        # Root the trees at r. Compute the sum in O(N^3), with no division by small d_i.
        r=max(range(n),key=lambda i:abs(d[i]))
        z=[i for i in range(n) if i!=r]
        B=mp.matrix([[sum(K(i,j)*d[j] for j in range(n) if j!=i) if k==i else -K(i,k)*d[k]
                      for k in z] for i in z])
        total=mp.det(B)/d[r]
    def V(z):
        return mp.fprod((a-b)/mp.sqrt((a-b)**2+c*c) for i,a in enumerate(z) for b in z[:i])
    return (sum(y)-sum(x))**2*total*(V(y)/V(x))/(mp.fprod(d)*mp.sqrt(mp.det(gaudin(x,L))*mp.det(gaudin(y,L))))

if __name__=='__main__':
    mp.mp.dps=72
    tested=0
    for n in range(2,7):
        for L in map(mp.mpf,('0.7','5','20')):
            states=[roots(n,L,p) for p in range(n)]
            for p,x in enumerate(states):
                for q,y in enumerate(states):
                    if q<=p: continue
                    u=original(x,y,L)
                    v=tree(x,y,L,True)
                    w=tree(y,x,L)
                    err=max(abs(u-v),abs(u-w))
                    assert err<mp.mpf('1e-38'),(n,L,p,q,u,v,w)
                    if q==p+1:assert u>0 and min(residue(x,y))>0
                    tested+=1
            print('N,L',n,L,'normalized F01',mp.nstr(tree(states[0],states[1],L)*L/n,15))
    print('direct determinant, Prufer sum and reversed rooted minor:',tested,'pairs')
