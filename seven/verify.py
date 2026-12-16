"""Independent all-orders check of the N=49 upper endpoint.

Input data: M. T. Short, Minimum length of symmetric qubit codes at
distance six and bounds at distance eight, v1, section 10,
https://doi.org/10.5281/zenodo.25184729 (CC BY 4.0). The five column
indices and scaled centre specify the example, not an exact codeword.
Run with Python 3.12.3 and python-flint 0.9.0; do not disable assertions.
"""
from math import comb
from flint import fmpz_mat as Z, fmpq_mat as Q, fmpq as rational

N=49
center=[10**12,-228870887476,400333181136,-527658111589,820976539992,
        -635919376302,-753229419263,14211827143,-288908854239]
columns=[(20,2),(36,6),(28,2),(24,2),(16,4)]

def kraw(w):
    # Recurrence from (1-y^2) P' = (N-2w-Ny) P.
    k=[1,N-2*w]
    for j in range(1,36):
        q,r=divmod((N-2*w)*k[-1]-(N-j+1)*k[-2],j+1)
        assert not r
        k.append(q)
    return k

def frame(w):
    k=kraw(w)
    return [(2**s)*(2**24*(j==w)+2*(w%4==0)*k[j]) for j,s in columns]

# For every loss order t and every lost-photon split i,
# the real and imaginary maps from parameters to output amplitudes.
# Their common row normalization sqrt((N)_t binom(N-t,h)) enters
# the overlaps exactly as the diagonal metric below (omit (N)_t).
def maps(t,i,flip):
    rows=[frame(N-h-i if flip else h+i) for h in range(N-t+1)]
    return Z([r+[0]*4 for r in rows]), Z([[0]*5+r[1:] for r in rows])

def forms(t):
    X=[[maps(t,i,flip) for i in range(t+1)] for flip in [False,True]]
    D=Z(N-t+1,N-t+1)
    for h in range(N-t+1):D[h,h]=comb(N-t,h)
    def overlap(U,V):
        x,y=U
        a,b=V
        re=x.transpose()*D*a+y.transpose()*D*b
        im=x.transpose()*D*b-y.transpose()*D*a
        return re+re.transpose(),im+im.transpose()
    for i in range(t+1):
        for j in range(t+1):
            ff=overlap(X[0][i],X[0][j])
            gg=overlap(X[1][i],X[1][j])
            fg=overlap(X[0][i],X[1][j])
            yield from (ff[0]-gg[0],ff[1]-gg[1],*fg)

def flat(A):
    return [a for row in A.tolist() for a in row]

def all_orders():
    rows=[]
    for t in range(8):
        layer=list(forms(t))
        assert len(layer)==4*(t+1)**2
        rows.extend(map(flat,layer))
        print('loss order',t,'constraints',len(layer),'cumulative rank',Z(rows).rank())
    assert len(rows)==816
    # Choose a canonical row-space basis, without selecting the paper's equations.
    reduced,rank=Q(rows).rref()
    assert rank==8
    return Q(reduced.tolist()[:rank])

def quadratic(row):
    return Q(9,9,row)

def check_basis(B,v):
    x=Q([[u] for u in v])
    J=Q([flat(2*quadratic(row)*x)[1:] for row in B.tolist()])
    inverse=J.inv()
    T=inverse*B
    A=[quadratic(row) for row in T.tolist()]
    residual=max(abs((x.transpose()*m*x)[0,0]) for m in A)
    deriv=2*max(sum(abs(m[j,k]) for j in range(1,9) for k in range(1,9)) for m in A)
    # Explicit norm witness: at least one coordinate of the first word
    # has real part bounded away from zero throughout the entire box.
    gap=max(abs(sum(b*c for b,c in zip(frame(w),v[:5])))-sum(map(abs,frame(w)[1:]))
            for w in range(N+1))
    return residual,deriv,gap

if __name__=='__main__':
    B=all_orders()
    r,L,gap=check_basis(B,center)
    print('residual, derivative (display only)',float(r),float(L),'norm witness',gap)
    assert r<rational(9,25) and L<rational(1,10**10) and gap>0
    # A misplaced imaginary sign must not pass this fixed-box certificate.
    damaged=center[:-1]+[-center[-1]]
    assert check_basis(B,damaged)[0]>1
    # A code tolerating eight losses would have to satisfy these too.
    # Find an order-eight form with a definite sign throughout the box.
    x=Q([[u] for u in center])
    def excludes(A):
        M=Q(A)
        variation=sum(abs(t) for t in flat(2*M*x)[1:])+sum(
            abs(M[j,k]) for j in range(1,9) for k in range(1,9))
        return abs((x.transpose()*M*x)[0,0])>variation
    assert any(excludes(M) for M in forms(8))
    print('N=49 contraction verified; flipped sign rejected; order eight fails')
