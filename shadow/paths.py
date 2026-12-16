"""Exhaustive small collision test and exact controls for the circuit lemmas."""
from itertools import product,combinations
from fractions import Fraction as F
from candidate import circuit,propagate,bits,score,optimum
from verify import axis_loss

def omega(p,q):
    return ((p[0]&q[1]).bit_count()+(q[0]&p[1]).bit_count())%2

def plus(p,q):
    return (p[0]^q[0],p[1]^q[1])

def allowed(axes):
    # A failed test means only "not certified". Find dependencies of
    # each support. Use the full linear obstruction of circuits.md.
    r=len(axes)
    forms=[sum(omega(x,y)<<j for j,y in enumerate(axes[:i]))
           for i,x in enumerate(axes)]
    for mask in range(1,1<<r):
        total=(0,0)
        for j,x in enumerate(axes):
            if (mask>>j)&1:
                total=plus(total,x)
        if total!=(0,0):
            continue
        d=sum(((z&mask).bit_count()%2)<<i for i,z in enumerate(forms))
        basis={}
        count=max(1,max(max(x).bit_length() for x in axes))
        for i,(x,y) in enumerate(axes):
            if (mask>>i)&1:
                v=(forms[i]^(d&(1<<i))) | (x<<r) | (y<<(r+count))
                rhs=1^((d>>i)&1)
            elif (d>>i)&1:
                v,rhs=1<<i,0
            else:
                continue
            row=(v<<1)|rhs
            while row>1 and row.bit_length() in basis:
                row^=basis[row.bit_length()]
            if row==1:
                break
            if row:
                basis[row.bit_length()]=row
        else:
            return False
    return True

def collision(axes,inputs):
    for p in inputs:
        paths={p}
        for a in axes:
            switched=[plus(q,a) for q in paths if omega(q,a)]
            if not paths.isdisjoint(switched):
                return True
            paths.update(switched)
    return False

def mixture(k,gates):
    # Deterministic transvections and independent classical choices.
    _,turns=circuit([k,gates])
    columns=[]
    for letters in product('IXZY',repeat=k):
        p=bits(letters)
        mix={}
        for choices in product(range(2),repeat=len(turns)):
            q=p
            weight=1
            for take,(x,z,c,s,d) in zip(choices,turns):
                if take and omega(q,(x,z)):
                    q=plus(q,(x,z))
                weight*=(s if take else c)**2
            if weight:
                mix[q]=mix.get(q,0)+weight
        quantum={q:w*w for q,w in propagate(p,turns).items()}
        columns.append(mix==quantum)
    return all(columns)

def paths():
    labels=[bits(q) for q in product('IXZY',repeat=2)]
    passed=failed=0
    for axes in product(labels[1:],repeat=4):
        ok=allowed(axes)
        collides=collision(axes,labels)
        assert not (ok and collides)
        passed+=int(ok)
        failed+=int(collides)
    print('two-qubit lists of length four:',15**4,'passing',passed,'colliding',failed)
    dep=[[p,2,1] for p in ['XI','ZI','IX','YX']]
    assert allowed([bits(p) for p,a,b in dep]) and mixture(2,dep)
    assert mixture(2,[['XI',1,2],['IZ',2,3],['XZ',2,1]])
    assert not mixture(2,[['XX',2,1],['XX',2,-1]])
    triple=[bits(t) for t in ('IX','IZ','IY')]
    assert not allowed(triple) and collision(triple,labels)
    assert not mixture(2,[['IX',2,1],['IZ',2,1],['IY',2,1]])
    many=[bits(w) for w in ('ZIII','IZII','ZZII','IIZI','IIIZ','IIZZ')]
    assert allowed(many)
    print('dependent lists and coherent cancellation checked')

def sidon():
    # Perturb the first two output sites on eight qubits. Compute their
    # complete two-site action directly and leave the other six untouched.
    import numpy as np
    from controls import realify, optimum_gates
    one={'I':np.eye(2),'X':np.array([[0,1],[1,0]]),
         'Y':np.array([[0,-1j],[1j,0]]),'Z':np.diag([1,-1])}
    P={''.join(w):realify(np.kron(one[w[0]],one[w[1]]))
       for w in product('IXZY',repeat=2)}
    J=realify(1j*np.eye(4))
    names=['II','XI','ZI','YX','YZ']
    coeff=[1,2,-1,3,2]
    U=P['II']+sum(t*(J @ P[w]) for t,w in zip(coeff[1:],names[1:]))
    L=sum(a*a for a in coeff)
    assert np.array_equal(U @ U.T,L*P['II'])
    local={}
    for word,A in P.items():
        M=U @ A @ U.T
        local[bits(word)]=sum(3**q.count('I')*int(np.sum(M*B))**2 for q,B in P.items())
    k=8
    base=optimum_gates(k)
    _,turns=circuit([k,base])
    total=0
    for w in product('XYZ',repeat=k):
        (x,z),=propagate(bits(w),turns)
        total+=local[x>>6,z>>6]*3**(6-((x|z)&63).bit_count())
    actual=F(total,(8*L)**2)
    shifts=set()
    predicted=F(optimum(k))
    for i,j in combinations(range(len(names)),2):
        x,z=plus(bits(names[i]),bits(names[j]))
        assert (x,z) not in shifts
        shifts.add((x,z))
        digits=[(x&1)+2*(z&1),(x>>1)+2*(z>>1)]+[0]*6
        predicted-=F(4*(coeff[i]*coeff[j])**2,L*L)*axis_loss(tuple(digits.count(s) for s in range(4)))
    assert actual==predicted<optimum(k)
    print('unique differences:',len(shifts),'direct score',actual)

    # Dropping the unique-difference hypothesis changes the answer:
    # two output-local rotations, with repeated pair differences.
    local_pair=base+[['XIIIIIII',1,1],['IXIIIIII',1,1]]
    assert score([8,local_pair])==optimum(8)
    false_loss=F(axis_loss((6,2,0,0)),2)
    assert false_loss>0
    print('repeated differences: actual loss 0 vs invalid prediction',false_loss)

if __name__=='__main__':
    paths()
    sidon()
