"""Independent enclosure of a nonlinear late seed in logarithmic time.

This particular seed is H^1, with ramps linear in log time. No topological
zero is computed. See the separate proof of the smooth finite-jet result.
"""
from flint import arb, ctx


def need(condition, why):
    if not condition:
        raise ArithmeticError(why)


def sources(j, n, t, e, lam, A, B):
    # Whole mesh cell [j/n,(j+1)/n] in z=log t.
    # Return t*|f_z|^2, e*t*Im(f*conj(f_z)), t*|f|^2.
    one=arb(1)
    if j<0:
        if j < -A*n:
            q=arb(j+(A+1)*n).union(arb(j+1+(A+1)*n))/n
            return t*(1+(lam*q)**2), t*e*lam*q**2, t*q**2
        return t*lam**2, t*e*lam, t
    if j<B*n:
        return e**2+one/4, e**2, one
    q=arb((B+1)*n-j-1).union(arb((B+1)*n-j))/n
    return (1+q/2)**2+(e*q)**2, (e*q)**2, q**2


def advance(R,P,Z,S,U,a):
    # Exact Green functions for constant sources. Their kernels have
    # fixed sign, so the same formula with source bounds encloses each cell.
    return (a*R+a*(1-a)*P+(1-a)**2*S/2,
            a*a*P+(1-a*a)*S/2,
            a*Z+(1-a)*U)

def late(n=256, A=45, B=22):
    ctx.prec=150
    one=arb(1)
    e,m,lam,X=3*one/4,one/4,21*one/32,one/4096
    need(type(n) is int and n>0 and A>=1 and B>=1, "bad mesh or cutoff")
    # E_log <= 1+lam^2+A lam^2+(1/4+e^2)+9/4+e^2,
    # charge integral <= (A+1)e lam+2e^2.
    K=1+(A+1)*lam**2+one/4+e**2+9*one/4+e**2
    H=(A+1)*e*lam+2*e**2
    need(K*X<one/10 and H*X<one/10,"large pulse")
    r=(1-K*X).union(one)
    Q=(1-H*X).union(one)
    a=(-one/n).exp()
    decay=a.union(one)
    R=P=Z=arb(0)
    bounds=[]
    for j in reversed(range(-(A+1)*n,(B+1)*n)):
        t=(arb(j)/n).exp().union((arb(j+1)/n).exp())
        E,J,w=sources(j,n,t,e,lam,A,B)
        S,U=r*E,r*r*J
        RI,PI,ZI=advance(R,P,Z,S,U,decay)
        g=(ZI-RI)*(r+Q)/(r*r)-m*m*r*r*w
        bounds.append(g.lower())
        R,P,Z=advance(R,P,Z,S,U,a)
    gap=(Z-R-P)*((A+1)*one).exp()
    need(gap>0, "no initial margin")
    low=arb(0)
    for g in reversed(bounds):
        # For negative g the worst partial integral is at the right
        # endpoint of the linear lower bound; otherwise use the left.
        low+=g/n
        need(low>0,"inadequate cumulative lower bound")
    return gap,low


if __name__=="__main__":
    g,d=late()
    need(g>arb("1.18") and d>4, "claimed margins")
    print("17664 cells: gap/X > 1.18, final gain/X > 4")
    for args in (dict(A=1),dict(B=1),dict(n=1),dict(A=990)):
        try:
            late(**args)
        except ArithmeticError as err:
            print("Uncertified",args,err)
        else:
            raise AssertionError("negative control did not fail")
