"""Enclose the predicted potential and the actual finite determinant in one
two-crossing geometry. The result makes no inference about the large-N limit."""
import json, sys
from pathlib import Path
from flint import acb, arb, ctx


def rational(a):
    if type(a) is not list or len(a)!=2 or not all(
            type(i) is int and abs(i)<=10**9 for i in a) or a[1]<=0:
        raise ValueError("rational")
    return arb(a[0])/a[1]


def integral(f,a,b):
    v=acb.integral(f,a,b,rel_tol=1e-20,abs_tol=1e-20)
    if not v.is_finite():
        raise ValueError("quadrature")
    return v


def prediction(x,y):
    pi=arb.pi()
    theta=39*pi/20
    alpha=arb(1)/4
    if not (y>0 and y<(9*pi/20).sin()):
        raise ValueError("height outside the long-arc chart")
    h=(1-y*y).sqrt()
    if not (-2*alpha < x-h < x+h < 2*alpha):
        raise ValueError("both circle intersections must be interior")
    E=acb(x,y)
    i=acb(0,1)
    def momentum(s,analytic):
        z=(E-i*(i*s).exp())/(2*alpha)
        return pi/2+i*((1-z*z).sqrt(analytic=analytic)+i*z).log(analytic=analytic)
    pts=[0, pi/2-y.asin(),3*pi/2+y.asin(),theta]
    A,B,C=[sign*integral(momentum,l,r).imag/theta
           for sign,l,r in zip([1,-1,1],pts,pts[1:])]

    def log_radius(p,analytic):
        z=x-2*alpha*p.cos()
        return (z*z+y*y).log(analytic=analytic)/2
    p=((x+h)/(2*alpha)).acos()
    q=((x-h)/(2*alpha)).acos()
    U=integral(log_radius,0,p).real/theta
    W=integral(log_radius,q,pi).real/theta
    if not all(v>0 for v in (A,B,C,U,W)):
        raise ValueError("unresolved positive costs")
    costs={"RDR":A+C, "DRD":B, "DDR":U+C, "RDD":A+W, "DDD":U+W}
    return alpha.log()+A+B+C,costs


def finite(x,y,n):
    with ctx.workprec(3*n+160):
        a=arb(1)/4
        t=acb(0,39*arb.pi()/(20*n)).exp()
        v=acb(0,1)
        e=acb(rational(x),rational(y))
        u,b=acb(0),acb(1)
        for _ in range(n):
            u,b=b,(e-v)*b-a*a*u
            v*=t
        if not abs(b)>0:
            raise ValueError("determinant unresolved")
        return abs(b).log()/n

def verify(case):
    ctx.prec=128
    if type(case) is not dict or set(case)!={"real","imag","N","word","gap","lo","hi","residual"}:
        raise ValueError("fields")
    n,word=case["N"],case["word"]
    if type(n) is not int or not 1<=n<=4096 or type(word) is not str:
        raise ValueError("dimension or history")
    x,y=case["real"],case["imag"]
    gap,lo,hi,tol=[rational(case[k]) for k in ("gap","lo","hi","residual")]
    if not (gap>0 and tol>0 and lo<hi):
        raise ValueError("bounds")
    base,costs=prediction(rational(x),rational(y))
    if word not in costs or not all(
            cost>costs[word]+gap for k,cost in costs.items() if k!=word):
        raise ValueError("winner or gap")
    f=base-2*costs[word]
    if not lo<f<hi:
        raise ValueError("prediction")
    finite_value=finite(x,y,n)
    loss=n*abs(finite_value-f)
    if not loss<tol:
        raise ValueError("finite determinant comparison")
    return f,loss


def distinct(pairs):
    if len(dict(pairs))!=len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)


if __name__=="__main__":
    if len(sys.argv)>2:
        sys.exit("usage: verify.py [examples.json]")
    path=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).with_name("examples.json")
    try:
        tests=json.loads(path.read_text(),object_pairs_hook=distinct)
        if type(tests) is not list or not 1<=len(tests)<=20:
            raise ValueError("nonempty list of at most twenty cases")
        for test in tests:
            val,loss=verify(test)
            print(test["word"],"F",val.str(12),"N",test["N"],"scaled absolute error",loss.str(12))
    except (ValueError,OSError,ArithmeticError,RuntimeError) as err:
        sys.exit("not certified: "+str(err))
    print("Finite comparisons certified.")
