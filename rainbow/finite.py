"""Finite-time, infinite-chain entropy enclosures at Delta=3. See bounds.md.
Python 3.12 / python-flint 0.9.0. Inputs restricted to a small exact format.
"""
from flint import fmpz_mat as Mat, arb as A, ctx
from fractions import Fraction as Q
from math import factorial
import json,sys
ctx.prec=256

def require(flag,reason):
    if not flag: raise ValueError(reason)

def ball(q):return A(q.numerator)/q.denominator

def errors(L,t,N):
    # For a shifted bond h+1/4, norm one. Outer shells and Taylor tail.
    delta=A(19).sqrt()/4*ball(t)**(L+1)*2**L/factorial(L+1)
    require(2*t<=Q(L+2,2) and 0<delta<A('0.25'),'chain too short')
    tail=delta*(A(4)/3*((L+2)*A(2).log()+1-delta.log())+A(16)/9*A(2).log())
    a=(2*L-1)*ball(t)
    eps=2*a**(N+1)/factorial(N+1)
    require(0<eps<A('0.25'),'insufficient Taylor degree')
    return tail,eps*(L*A(2).log()+1-eps.log())

def density(L,t,N):
    # column b corresponds to initial right register b; real and imaginary parts.
    D=1<<L
    X=Mat(D*D,D)
    for a in range(D):
        if all(((a>>i)&3) in (1,2) for i in range(0,L,2)):
            for b in range(D):
                X[a*D+b,b]=1
    # K=2 sum(h+I/4). On a mixed bond the block is [[-1,1],[1,-1]].
    K=Mat(D*D,D*D)
    for j in range(D*D):
        for i in range(2*L-1):
            if ((j>>i)&3) in (1,2):
                K[j,j]-=1
                K[j^(3<<i),j]+=1
            else: K[j,j]+=2
    a,b=t.numerator,2*t.denominator
    # Horner, common denominator b^N N! suppressed.
    U,V=X,Mat(D*D,D)
    scale=1
    for k in range(N,0,-1):
        scale*=b*k
        U,V=scale*X+a*(K*V),-a*(K*U)
    R,S=[Mat(D,D*D,Z.entries()) for Z in (U,V)]
    P=R*R.transpose()+S*S.transpose()
    T=S*R.transpose()-R*S.transpose()
    return P,T

def entropy(P,T):
    D=P.nrows()
    require(P==P.transpose() and T==-T.transpose(),'non-Hermitian')
    trace=sum(P[i,i] for i in range(D))
    require(trace>0,'zero vector')
    for i in range(D):
        for j in range(D):
            if i.bit_count()!=j.bit_count():
                require(P[i,j]==T[i,j]==0,'magnetization')
    S=A(0)
    for n in range(D.bit_length()):
        ix=[i for i in range(D) if i.bit_count()==n]
        k=len(ix)
        # Realification has each eigenvalue twice. No diagonalization in floats.
        M=Mat(2*k,2*k)
        for i,r in enumerate(ix):
            for j,s in enumerate(ix):
                M[i,j]=M[k+i,k+j]=P[r,s]
                M[i+k,j]=T[r,s]
                M[i,j+k]=-T[r,s]
        f=M.charpoly()
        roots=f.complex_roots()
        require(sum(mult for _,mult in roots)==2*k,'incomplete isolation')
        for z,m in roots:
            require(z.imag.contains(0) and m%2==0,'spectrum')
            if z.is_zero():continue
            v=z.real/A(trace)
            require(v>0,'root too close to zero')
            S-=m*v*v.log()/2
    return S

def bound(L,p,q,N):
    require(all(type(i) is int for i in (L,p,q,N)),'integers only')
    require(L in (2,4) and 1<=p<=q<=10000 and 1<=N<=60,'format range')
    t=Q(p,q)
    outer,poly=errors(L,t,N)
    S=entropy(*density(L,t,N))
    return (S+A(0,(outer+poly).upper()))/ball(t),S,outer,poly

def verify(r):
    require(type(r) is list and len(r)==6,'record length')
    L,p,q,N,lo,hi=r
    require(type(lo) is int and type(hi) is int and 0<=lo<hi<=10**7,'ppm bounds')
    v,S,outer,poly=bound(L,p,q,N)
    require(v>A(lo)/10**6 and v<A(hi)/10**6,'unproved enclosure')
    print(r,'S_polynomial',S.str(14),'shell',outer.str(7),'Taylor',poly.str(7),
          'S/t edges',v.lower().str(11),v.upper().str(11))

if __name__=='__main__':
    with open(sys.argv[1]) as fp: data=json.load(fp)
    require(type(data) is list and 1<=len(data)<=12,'list size')
    for row in data:verify(row)
