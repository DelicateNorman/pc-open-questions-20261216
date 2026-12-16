"""Independent dense checks, malformed inputs and extremal directions."""
import itertools as it
import json
import random
from math import prod
from fractions import Fraction as F
import numpy as np
from candidate import score,judge,circuit,propagate,bits,optimum
from verify import axis_loss

def realify(m):
    return np.block([[m.real,-m.imag],[m.imag,m.real]]).astype(np.int64)

def dense(k,gates):
    # The four entries and their Kronecker products only use 0, +/-1, +/-i.
    one={'I':np.eye(2),'X':np.array([[0,1],[1,0]]),
         'Y':np.array([[0,-1j],[1j,0]]),'Z':np.diag([1,-1])}
    basis={}
    for word in it.product('IXYZ',repeat=k):
        p=np.ones((1,1))
        for letter in word:
            p=np.kron(p,one[letter])
        basis[''.join(word)]=realify(p)
    d=2**k
    ident=np.eye(2*d,dtype=np.int64)
    J=realify(1j*np.eye(d))
    U=ident
    L=1
    for word,a,b in gates:
        U=(a*ident+b*(J @ basis[word])) @ U
        L*=a*a+b*b
    # Bound from the sum of absolute row coefficients of each gate.
    assert (2*d)**3*prod((abs(a)+abs(b))**2 for _,a,b in gates)<2**62
    assert np.array_equal(U @ U.T,L*ident)
    _,turns=circuit([k,gates])
    total=0
    for word,P in basis.items():
        if 'I' in word:
            continue
        M=U @ P @ U.T
        sparse=propagate(bits(word),turns)
        for label,Q in basis.items():
            t=int(np.sum(Q*M))
            assert t==2*d*sparse.get(bits(label),0)
            total+=t*t*3**label.count('I')
    return F(total,(2*d*L)**2)

def optimum_gates(k):
    return [['Z'*k,1,1],['X'*k,1,1]]

def test():
    rng=random.Random(261004621)
    for k in range(1,5):
        for _ in range(5):
            gates=[[''.join(rng.choices('IXYZ',k=k)),rng.randrange(1,4),rng.randrange(-3,4)]
                   for j in range(5)]
            assert dense(k,gates)==score([k,gates])<=optimum(k)
    print('20 dense circuits: all full-input transfer entries matched')
    for k in range(1,11):
        assert score([k,optimum_gates(k)])==optimum(k)
    print('dual-axis scores verified for 1..10')
    for k in (7,8,9):
        for word in ['X'+'I'*(k-1), 'Y'*k, 'ZX'+'I'*(k-2),'XYZ'+('Z'*(k-3))]:
            diff=optimum(k)-score([k,optimum_gates(k)+[[word,2,1]]])
            hist=tuple(word.count(c) for c in 'IXZY')
            assert diff==F(16,25)*axis_loss(hist)
    print('12 exact rotation losses matched')
    bad=['{}','not JSON','[1]', '[1, 0]', '[true, []]', '[0, []]']
    bad.extend(json.dumps([2,[row]]) for row in
               (['XX',0,0],['Y',0,1],['XX',1],['ZZ',True,1],
                ['XI',1,0.5],['AX',2,3],['ZZ',1,'2']))
    for text in bad:
        try:
            judge(text)
        except ValueError:
            continue
        raise AssertionError(text)
    assert not judge(json.dumps([8,optimum_gates(8)]))[0]
    print(len(bad),'malformed inputs rejected; equality is not a violation')

if __name__=='__main__':
    test()
