"""Exact finite Taylor test for the conditional theorem, not an existence test."""
from fractions import Fraction as Q
import json
import sys

ZERO=Q(0)
def require(ok,why):
    if not ok:raise ValueError(why)

# Keys are monomial powers, values are coefficients (not derivatives).
def cut(a,n):
    return {ij:v for ij,v in a.items() if v and sum(ij)<=n}

def add(*args):
    r={}
    for p in args:
        for i,v in p.items():
            r[i]=r.get(i,ZERO)+v
    return cut(r,11)

def times(c,a):
    return {i:c*v for i,v in a.items() if c*v}

def mul(a,b):
    r={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            if i+j+k+l>11:continue
            key=(i+k,j+l)
            r[key]=r.get(key,ZERO)+v*w
    return cut(r,11)

def partial(a,k):
    return {(i-(k==0),j-(k==1)):v*(i,j)[k] for (i,j),v in a.items() if (i,j)[k]}

def grad(a):return (partial(a,0),partial(a,1))
def J(v):return (times(-1,v[1]),v[0])
def dot(a,b):return add(mul(a[0],b[0]),mul(a[1],b[1]))
def curl(v):return add(partial(v[1],0),times(-1,partial(v[0],1)))
def lap(a):return curl(J(grad(a)))
def at(a):return a.get((0,0),ZERO)

def particular(b,q):
    """Solve b dot grad(phi)=-q through degree nine, zero on a transverse axis."""
    i=0 if at(b[0]) else 1
    c,d=at(b[i]),at(b[1-i])
    require(c!=0,'critical point')
    phi={}
    def key(j,k):
        return (j,k) if i==0 else (k,j)
    for n in range(10):
        rhs=times(-1,add(q,dot(b,grad(phi))))
        for j in range(n+1):
            k=n-j
            v=(rhs.get(key(j,k),ZERO)-d*(k+1)*phi.get(key(j,k+1),ZERO))/(c*(j+1))
            if v:phi[key(j+1,k)]=v
    require(not cut(add(dot(b,grad(phi)),q),9),'transport solve failed')
    return J(grad(phi))

def matrix(S,St,nu,kappa):
    g=grad(S)
    b=J(g)
    H=lap(S)
    A=dot(g,g)
    v=particular(b,add(times(kappa,H),times(-1,St)))
    tangent=lambda a:dot(b,grad(a))
    Y=tuple(tangent(z) for z in v)
    row=[A,H,times(-nu,mul(A,A)),
         add(times(kappa-2*nu,mul(A,H)),times(-2*nu,dot(g,grad(A)))),
         add(times(kappa-nu,add(mul(H,H),times(2,dot(g,grad(H))))),
             times(-nu,lap(A)),times(2,dot(b,Y))),
         add(times(kappa-nu,lap(H)),times(2,curl(Y))),
         times(Q(1,2),tangent(A)),tangent(H)]
    W=[]
    for j in range(8):
        W.append([at(a) for a in row])
        if j<7:row=[cut(tangent(cut(a,7-j)),6-j) for a in row]
    return W

def det(W):
    rows=[list(a) for a in W]
    result=Q(1)
    for i in range(len(rows)):
        k=next((j for j in range(i,len(rows)) if rows[j][i]),None)
        if k is None:return ZERO
        if k!=i:
            result=-result
            rows[i],rows[k]=rows[k],rows[i]
        p=rows[i][i]
        result*=p
        for j in range(i+1,len(rows)):
            r=rows[j][i]/p
            for m in range(i+1,len(rows)):
                rows[j][m]-=r*rows[i][m]
    return result

def pair(z):
    require(type(z) is list and len(z)==2 and all(type(v) is int and abs(v)<10**250 for v in z)
            and z[1]>0,'invalid rational')
    return Q(*z)

def jet(rows,order):
    require(type(rows) is list and len(rows)<=(order+1)*(order+2)//2,'size')
    a={}
    for row in rows:
        require(type(row) is list and len(row)==4,'term')
        i,j=row[:2]
        require(type(i) is type(j) is int and min(i,j)>=0 and i+j<=order and (i,j) not in a,'powers')
        a[i,j]=pair(row[2:])
    return a

def verify(r):
    require(type(r) is dict and set(r)=={'S','St','nu','kappa','det'},'schema')
    nu,k=pair(r['nu']),pair(r['kappa'])
    target=pair(r['det'])
    require(nu>0 and k>0 and target!=0,'positive parameters and nonzero determinant required')
    W=matrix(jet(r['S'],11),jet(r['St'],9),nu,k)
    ans=det(W)
    require(ans==target,'determinant mismatch')
    return ans

def unique(entries):
    d=dict(entries)
    require(len(d)==len(entries),'duplicate key')
    return d

if __name__=='__main__':
    try:
        require(len(sys.argv)==2,'use python jet.py sample.json')
        with open(sys.argv[1],encoding='utf8') as f:
            obj=json.load(f,object_pairs_hook=unique)
        print('Verified local determinant only:',verify(obj))
    except (ValueError,TypeError,ArithmeticError,OSError,RecursionError) as exc:
        sys.exit('REJECT: '+str(exc))
