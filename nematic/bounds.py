"""Integer witnesses for the crossover pressure coefficient. Standard library."""
from fractions import Fraction as Q


def apply(x, r, edge):
    # 2 K_r(1,1) + edge (X_1 + X_r)
    n = 1 << r
    out = [0]*n
    for i in range(r):
        mask = 1<<i
        scale = 2 + (edge if i in (0,r-1) else 0)
        for j in range(n):
            out[j] += scale*x[j^mask]
    for i in range(r-1):
        mask = 3<<i
        for j in range(n):
            if j&mask in (0,mask):
                out[j] += 2*x[j^mask]
    return out


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def witness(r, edge):
    x = [1]*(1<<r)
    for _ in range(80):
        y = apply(x,r,edge)
        scale = max(y)
        x = [max(1,(v<<90)//scale) for v in y]
    return x


def certify(r, lo, hi, goal_low, goal_high):
    if (r<2 or len(lo)!=1<<r or len(hi)!=1<<r or
        min(hi)<=0 or any(type(t)!=int for t in lo+hi)):
        raise ValueError("shape or positivity")
    n = dot(lo,lo)
    if n==0:
        raise ValueError("zero trial")
    bulk = Q(dot(lo,apply(lo,r,0)),2*n)
    left,right = [Q(sum(lo[j]*lo[j^(1<<i)] for j in range(len(lo))),n)
                  for i in (0,r-1)]
    lower = (bulk+left*right/2)/(2*r)
    upper = max(Q(y,x) for x,y in zip(hi,apply(hi,r,-1)))/(4*(r-1))
    if lower<=goal_low or upper>=goal_high or lower>upper:
        raise ValueError("target not certified")
    return lower, upper


if __name__=="__main__":
    r=12
    a,b = witness(r,1),witness(r,-1)
    low,high = Q(769,1000),Q(773,1000)
    L,U = certify(r,a,b,low,high)
    print("R",r,"exact tests: 0.769 < F(1,1) < 0.773")
    print("rounded trial bounds",float(L),float(U))
    for trial in [(a,[0]+b[1:],low,high),
                  ([1]*len(a),b,low,high),
                  (a,b,Q(77,100),high),
                  (a,b,low,Q(772,1000))]:
        try:
            certify(r,*trial)
        except ValueError as e:
            print("rejected:",e)
        else:
            raise ArithmeticError("negative control")
