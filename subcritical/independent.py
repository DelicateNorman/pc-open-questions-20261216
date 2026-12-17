"""Symbolic matrix variation, pole profiles and numerical surface parametrization."""
import sympy as sy
import mpmath as mp


def sym_check():
    t=sy.Symbol('t')
    A=sy.Matrix(3,3,sy.symbols('a:9'))
    def inner(B,C):
        return sy.trace(B.T*C)
    Q=A.T*A
    P=inner(A,A)
    for i in range(3):
        for j in range(3):
            B=sy.zeros(3)
            B[i,j]=1
            C=sy.eye(3)+t*B
            # Derivative of |A adj C|^2, without unit normalization.
            AC=A*C.adjugate()
            L=inner(C.T*C,sy.eye(3)*P-Q)
            err=sy.diff(L-inner(AC,AC),t).subs(t,0)
            if sy.expand(err)!=0:
                raise ArithmeticError((i,j,err))
    r,z=sy.symbols("r z",positive=True)
    for sign in [-1,1]:
        f=(1+sign*r)*z
        dist2=f**2-f*z+sy.Rational(1,4)
        if sy.expand(dist2-sy.Rational(1,4)-sign*r*(1+sign*r)*z*z)!=0:
            raise ArithmeticError("signed distance near a pole")
    # Independent check of the shifted-core Taylor bound for s=p/2:
    # derivative of the scalar remainder equals the convex tangent deficit.
    s,h=sy.symbols("s h",positive=True)
    rem=(z+h)**s-s*h*(z+h)**(s-1)-z**s
    expected=s*((z+h)**(s-1)+(1-s)*h*(z+h)**(s-2)-z**(s-1))
    if sy.simplify(sy.diff(rem,z)-expected)!=0:
        raise ArithmeticError("tangent remainder")
    print("9 matrix directions, both signed pole identities, scalar remainder OK")


def point(theta,phi,L,k):
    # Polar coordinates at the sphere center, radius 1/2.
    shift=phi+k*mp.cos(theta)
    return (mp.sin(theta)*mp.cos(shift)/2,mp.sin(theta)*mp.sin(shift)/2,
            L*(1+mp.cos(theta))/2)


def norm2(v):
    return sum(a*a for a in v)


def integrand(t,L,k,area):
    # Rotation equivariance makes both densities independent of the azimuth.
    p=mp.mpf('0.37')
    dt=[mp.diff(lambda x:point(x,p,L,k)[i],t) for i in range(3)]
    dp=[mp.diff(lambda x:point(t,x,L,k)[i],p) for i in range(3)]
    if area:
        cross=[dt[i-2]*dp[i-1]-dt[i-1]*dp[i-2] for i in range(3)]
        return 4*mp.sqrt(norm2(cross))
    return 2*(norm2(dt)*mp.sin(t)+norm2(dp)/mp.sin(t))


if __name__=="__main__":
    sym_check()
    mp.mp.dps=60
    for L,k in [(1,0),(2,0),(1,1),(1,-3),(2,2)]:
        vals=[mp.quad(lambda t:integrand(t,L,k,a), [0,mp.pi/2,mp.pi],
                      method="gauss-legendre") for a in [False,True]]
        expected=[mp.mpf(4+2*L*L)/3+mp.mpf(8*k*k)/15,
                  2 if L==1 else 1+4*mp.pi/(3*mp.sqrt(3))]
        error=max(abs(a-b) for a,b in zip(vals,expected))
        print("stretch",L,"twist",k,"direct / pi",mp.nstr(vals[0],16),
              "area cost / pi",mp.nstr(vals[1],16),"error",mp.nstr(error,5))
        if error>mp.mpf('1e-47'):
            raise ArithmeticError("surface check")
