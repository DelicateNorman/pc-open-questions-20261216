"""Independent matrix construction, line products, and arithmetic controls."""
from collections import Counter
from itertools import product
from pathlib import Path
import numpy as np

if not __debug__:
    raise RuntimeError("run without -O")
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],dtype=complex)
Z=np.diag([1.,-1.])
Y=np.array([[0,-1j],[1j,0]])
basis=[I,X,Z,Y]
theta=np.kron(np.eye(16),Y)
eye=np.eye(32)
assert np.array_equal(theta @ theta.conj(),-eye)
D={}
for letters in product(range(4),repeat=5):
    P=np.array([[1.]])
    label=0
    for k,j in enumerate(letters):
        P=np.kron(P,basis[j])
        label+=(j%2 + 32*(j//2))<<(4-k)
    if label and np.array_equal(P @ theta,theta @ P.conj()):
        D[label]=P
assert len(D)==495
points=sorted(D)
P=np.array([D[x] for x in points])
# Compare literal operator products. All entries at this stage are small
# Gaussian integers, exactly representable as binary64.
def key(matrix):
    # The first nonzero entry detects the phase modulo the sign.
    w=matrix.flat[np.flatnonzero(matrix)[0]]
    s=1 if w.real+w.imag>0 else -1
    a=s*matrix
    return (a.real.astype(np.int8).tobytes(),a.imag.astype(np.int8).tobytes()),s

lookup={}
for i,A in enumerate(P):
    tag,z=key(A)
    lookup[tag]=(i,z)
lines=[]
all_counts=np.zeros(len(P),dtype=int)
for i,A in enumerate(P[:-1]):
    prod=A@P[i+1:]
    for k in np.flatnonzero((prod==prod.conj().transpose(0,2,1)).all(axis=(1,2))):
        j=int(i+1+k)
        tag,z=key(prod[k])
        m,t=lookup[tag]
        if m<=j:
            continue
        assert np.array_equal(prod[k],z*t*P[m])
        lines.append((i,j,m,z*t))
        all_counts[[i,j,m]]+=1
assert len(lines)==19635 and np.all(all_counts==119)
a,b,c,sign=np.array(lines).T

base=P.sum(axis=0)+eye
assert np.all(base.real%4==0) and np.all(base.imag%4==0)
bad=sign<0
assert bad.sum()==8020
degree=lambda ix:np.bincount(np.concatenate([a[ix],b[ix],c[ix]]),minlength=len(P))
assert not np.any(degree(bad)%2)
print("Antiunitary and direct products:",len(P),len(lines),int(bad.sum()),
      "all-plus local counts even; complete sum divisible by 4")

def mul(A,B):
    u,v=A
    x,y=B
    return u@x-v@y,u@y+v@x


def powercheck(bits,full=False):
    f=1-2*np.array(bits,dtype=int)
    missed=f[a]*f[b]*f[c]!=sign
    d=int(missed.sum())
    shift=5+2*(d%2)
    A=(P*f[:,None,None]).sum(axis=0)
    rhs=495*eye+(P*((238-4*degree(missed))*f)[:,None,None]).sum(axis=0)
    assert np.array_equal(A@A,rhs)
    C=(A+shift*eye)/2
    assert np.all(C.real%1==0) and np.all(C.imag%1==0)
    C=tuple(z.astype(np.int64).astype(object) for z in (C.real,C.imag))
    J=eye.astype(int).astype(object)
    H=(J,0*J)
    p=[16]
    E=[1]
    for j in range(1,17):
        H=mul(H,C)
        assert H[1].trace()==0 and H[0].trace()%2==0
        p.append(H[0].trace()//2)
        r=-sum(E[j-i]*p[i] for i in range(1,j+1))
        assert r%j==0
        E.append(r//j)
        assert p[-1]%2**(j//2+3+(j%4==0))==0
    rank=max(j for j,x in enumerate(E) if x)
    assert rank>=8 or (p[4]%128==p[5]%128==p[6]%256==0)
    assert p[3]==2*(6*(19635-2*d)+3*shift*495+shift**3)
    if full:
        return d,rank,p,E
    return d,rank,p[:4]

bits=list(map(int,Path(__file__).with_name("witness.txt").read_text().strip()))
assert len(bits)==495
result=powercheck(bits)
assert result[0]==7087
print("witness: violations, pair rank, powers",result)
rng=np.random.default_rng(41708)
for sample in [[0]*495,[1]*495,bits[::-1],*(rng.integers(0,2,495) for _ in range(10))]:
    powercheck(sample)
print("13 additional signed matrix controls passed")
