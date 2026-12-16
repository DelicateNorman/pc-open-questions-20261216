"""Certified bounds in the matched response model, not a verifier of a CFT.
Python 3.12 and python-flint 0.9.0. The logarithms in this example are natural.
"""
from flint import arb, arb_mat, arb_series, ctx, fmpq as Q, fmpq_poly as Poly

X = Poly([0,1])
F = (1+X)*(Q(3,2)-X)*(1-X/3)/3
D = 1+F.derivative().derivative()/2
LEFT, RIGHT = Q(1),Q(3,2)


def resolvent(t):
    # P(t)=E[lambda/(lambda+t)], R(t)=E[1/(lambda+t)] and R'(t).
    u = arb_series([arb(t)+arb(9)/4,1],prec=4).sqrt()/2
    p = (arb.pi()/4)*((u+arb(1)/4).gamma()/(u+arb(3)/4).gamma())**2
    if not t:
        assert p[0].contains(1)
        assert (-p[1]).overlaps(2*(1-arb(2).log())/3)
        return arb(1),-p[1],-p[2]
    r = (1-p[0])/t
    return p[0],r,(-p[1]-r)/t


def angular(poles):
    # h_i=lambda/(lambda+t_i). K,L,M average h_i h_j times 1,tau,tau^2.
    if not poles or any(type(t)!=int for t in poles) or poles[0]!=0 or sorted(set(poles))!=poles:
        raise ValueError("use increasing distinct nonnegative integer poles, starting at zero")
    P,R,Rp = map(list,zip(*(resolvent(t) for t in poles)))
    n = len(poles)
    K,L,M = (arb_mat(n,n) for _ in range(3))
    for i,s in enumerate(poles):
        for j,t in enumerate(poles):
            M[i,j] = -Rp[i] if i==j else (R[i]-R[j])/(t-s)
            L[i,j] = R[i]-t*M[i,j]
            K[i,j] = P[i]-t*L[i,j]
    for mat in (K,L,M):
        assert mat.overlaps(mat.transpose())
    return R,K,L,M


def integrate(p,side):
    primitive = p.integral()
    return primitive(RIGHT) if side==1 else -primitive(-LEFT)


def radial(degree):
    # Tuple in order left,right. All basis functions except the constant vanish at zero.
    one,zero = Poly([1]),Poly([])
    pieces = [((X/(-LEFT))**k,zero) for k in range(1,degree+1)]
    pieces += [(zero,(X/RIGHT)**k) for k in range(1,degree+1)]
    primal = [(one,one)]+pieces
    dual = [(-one,one)]+pieces+[(one/2,one/2)]
    def gram(basis,field):
        terms = []
        for pair in basis:
            if field:
                # Trial g=FD^2 P. Its derivative divided by D is polynomial.
                terms.append([((F.derivative()*D+2*F*D.derivative())*p+F*D*p.derivative(),p)
                              for p in pair])
            else:
                terms.append([(p,p.derivative()) for p in pair])
        weights = (D,F*D**3) if field else (D,F*D)
        def entry(i,j,k):
            return sum(integrate(terms[i][l][k]*terms[j][l][k]*weights[k],side)
                       for l,side in enumerate((-1,1)))
        return [[[entry(i,j,k) for j in range(len(basis))] for i in range(len(basis))]
                for k in range(2)]
    return gram(primal,True),gram(dual,False)


def matrix(n,A,B,C,E):
    indices = [(i,j) for i in range(n) for j in range(C.nrows())]
    return arb_mat([[A[i][l]*C[j,m]+B[i][l]*E[j,m] for l,m in indices] for i,j in indices])


def trials(degree,poles):
    if type(degree)!=int or degree<0:
        raise ValueError('degree must be a nonnegative integer')
    (A,B),(C,E) = radial(degree)
    R,K,L,M = angular(poles)
    size = len(A)
    primal = matrix(size,A,B,M,L)
    load = arb_mat([[u*F(0)*D(0)**2 if not i else arb(0)] for i in range(size) for u in R])
    dual = matrix(size,C,E,K,L)
    cross = arb_mat([[C[i][-1]*K[j,0]+E[i][-1]*L[j,0]]
                     for i in range(size) for j in range(len(R))])
    base = C[-1][-1]*K[0,0]+E[-1][-1]*L[0,0]
    v = primal.solve(load).mid()
    w = dual.solve(-cross).mid()
    return score((primal,load,dual,cross,base),v,w)


def score(data,v,w):
    primal,load,dual,cross,base = data
    # Any finite real coefficient vectors work. Continuity and the flux jump
    # are built into the bases. Re-evaluate the original two quadratic forms.
    low = (v.transpose()*(2*load-primal*v))[0,0]
    high = base+(w.transpose()*(2*cross+dual*w))[0,0]
    if not (low.is_finite() and high.is_finite() and low<high):
        raise ArithmeticError('bounds inconclusive; increase precision')
    return 2*low.lower(),2*high.upper()


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    with ctx.workprec(384):
        for degree,count in ((3,3),(6,5),(10,7),(14,9)):
            low,high = trials(degree,[0]+[4**j for j in range(count-1)])
            B = arb(2*LEFT*RIGHT/(LEFT+RIGHT))
            s = 1/arb(F(0)).sqrt()
            if degree==14:
                assert arb('0.1683837')<low<high<arb('0.1684178')
                assert arb('1.45887')<s*(B-high)<s*(B-low)<arb('1.45893')
            print('degree',degree,'angular',count,'J',low.str(12),high.str(12),
                  'ratio', (s*(B-high)).str(12),(s*(B-low)).str(12),flush=True)
