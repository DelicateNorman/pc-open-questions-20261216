"""Independent polynomial integrations. Requires SymPy."""
import sympy as s
x,y,d=s.symbols("x y d")

def exact(h):
    signs=[1,-1]*(len(h)//2)
    def partial(z):
        a=0
        t=[]
        for l in z:
            t.append(a)
            a+=l
        return t
    dz=[e*g for e,g in zip(signs,h)]
    z=partial(dz)
    avg=s.expand(sum(g*(a+b/2) for a,b,g in zip(z,dz,h)))
    z=[s.expand(a-avg) for a in z]
    f=partial([g*(a+b/2) for a,b,g in zip(z,dz,h)])
    avg=s.expand(sum(g*(c+a*g/2+b*g/6) for a,b,c,g in zip(z,dz,f,h)))
    f=[s.expand(c-avg) for c in f]
    A=sum(g*(a**2+a*b+b**2/3) for a,b,g in zip(z,dz,h))
    J=sum(g*(4-d*e)*(c*c+c*a*g+(a*a+e*c)*g*g/3+a*e*g**3/4+g**4/20) for a,c,g,e in zip(z,f,h,signs))
    return s.factor(48*A),s.expand(48**2*J)


def zero(z):
    if s.expand(z) != 0:
        raise ArithmeticError(s.factor(z))


if __name__ == '__main__':
    F,J=exact([(1+x)/4,(1+y)/4,(1-x)/4,(1-y)/4])
    p,q=1-x*x,1-y*y
    zero(F-1+3*p*q/4)
    zero(J-s.Rational(24,5)+3*p*q+3*p*q*((1-d)*p+(1+d)*q)/4)
    print("all four-layer widths and contrasts: F,J identities verified")
    a,t,b,z=s.symbols("a t b z",real=True)
    def avg(expr):
        return s.integrate(s.expand(expr),(z,0,1))
    # General-string arc: evaluate G with explicit m,x.
    v=b+t*(3*z*z-1)/2
    G=4*v*v-2*a*v+8*a*a/5+(2*v-16*a/5)*3*t*z*z
    zero(avg(G)-4*(b+(t-a)/4)**2-27*(t-a)**2/20)
    print("one-sided comparison square: zero residual")
    # Two halves traversed in opposite time coordinates, z=x/H.
    v1=b+3*t*(z*z-1)/2
    v2=2*b-v1
    s2=3*t*z*z
    def cost(v):
        return 4*v*v-2*d*a*v+24*a*a/5+(2*d*v-48*a/5)*s2
    zero(avg((cost(v1)+cost(v2))/2)-4*b*b-2*d*b*(t-a)-24*(t-a)**2/5)
    zero(avg((v2-b)*s2/2)-3*t*t/10)
    print("two-sided fastest arc and upper-half loss: zero residuals")
