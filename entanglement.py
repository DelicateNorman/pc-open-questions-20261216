"""SUM on C^6 tensor C^6: exact witness and false witness.
Use SymPy; compare the matrix test to a two-index partial trace.
"""
from sympy import Matrix, eye, zeros, sqrt, I, ones, Rational
from itertools import product

d=6
U=zeros(d*d)
for i,j in product(range(d),repeat=2):
    U[d*i+(i+j)%d,d*i+j]=1
assert U.H*U==eye(d*d)
z=(1+I*sqrt(3))/2
phases=[(z**j).expand() for j in range(d)]
F=Matrix(d,d,lambda i,j:phases[(i*j)%d]/sqrt(d))
assert (F.H*F-eye(d)).expand().is_zero_matrix

def check(A):
    B=(U*A.reshape(d*d,1)).reshape(d,d)
    valid=all((M.H*M-eye(d)).expand().is_zero_matrix for M in (A,B))
    # Construct a density matrix by mapping basis kets, with no reshape.
    ket=zeros(d*d,1)
    for i,j in product(range(d),repeat=2):
        ket[i*d+(j+i)%d]=A[i,j]/sqrt(d)
    rho=(ket*ket.H).expand()
    left=Matrix(d,d,lambda i,j:sum(rho[i*d+l,j*d+l] for l in range(d)))
    right=Matrix(d,d,lambda i,j:sum(rho[l*d+i,l*d+j] for l in range(d)))
    assert (left-B*B.H/d).expand().is_zero_matrix
    assert (right-B.T*B.conjugate()/d).expand().is_zero_matrix
    assert valid==bool(left==right==eye(d)/d and A.rank()==d and (A.H*A-eye(d)).expand().is_zero_matrix)
    return B.rank(),(left**2).trace().expand(),valid

print('Schmidt rank, purity, valid')
for name,M,expected in [
    ('identity',eye(d),(3,Rational(1,3),False)),
    ('Fourier',F,(6,Rational(1,6),True)),
    ('flat product',ones(d)/sqrt(d),(1,1,False))]:
    got=check(M)
    assert got==expected
    print(name,got)
assert (U*F.reshape(d*d,1)).reshape(d,d)==Matrix(d,d,lambda i,j:F[i,(j-i)%d])
