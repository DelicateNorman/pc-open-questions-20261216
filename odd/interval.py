"""Independent monotone-interval proof, without expanding a polynomial."""
from fractions import Fraction as R


def f(x):
    return R(7,500)+R(1,5)/(1+x*R(23,24000))**24+R(537,500)/(1+x*R(77,8000))**24


def check():
    lam=R(19,20)
    c=R(9503,10000)
    b=2*c-lam-f(R(0))/2
    if b<=0:
        raise ArithmeticError("slope")
    end=R(256)
    tail=b-f(4*end)/2
    if tail<=0 or lam+tail*end<=R(500,7):
        raise ArithmeticError("tail")
    intervals=[(R(0),end,0)]
    leaves=deepest=0
    while intervals:
        l,h,d=intervals.pop()
        if lam+b*l-h*f(4*l)/2>1/f(h):
            leaves+=1
            deepest=max(deepest,d)
            continue
        if d>=40:
            raise ArithmeticError((l,h))
        t=(l+h)/2
        intervals.extend(((l,t,d+1),(t,h,d+1)))
    print("direct rational inequalities:",leaves,"cells, max depth",deepest,"and tail")


if __name__=="__main__":
    check()
