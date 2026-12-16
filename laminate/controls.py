"""Exact regression checks for tree orientation, allocations and support."""
from itertools import product
from sympy import I, Rational, symbols, cancel, conjugate
from verify import (a, b, G, QQ, cases, chain, check, coordinate, pure, join,
                    finish, mid, normal)
from trees import cleared, prove


def glue(axis, l, r):
    if l is None or r is None:
        return l or r
    return join(axis, l, r)


def grid(n, swap):
    count = boundary = missing = 0
    x, y, h, r = (2,1,3,1) if swap else (1,2,2,2)
    params = (b,a,QQ(3,5)) if swap else (a,b,QQ(2,5))

    def leaf(j,k):
        return pure(j,k) if k else None

    for u,v,d in product(range(n+1), repeat=3):
        ell = u*(n-d)+v*d
        t = 5*ell-h*n*n
        if t < 0:
            continue
        left = glue(r, leaf(x,h*(n-d)*u), leaf(y,h*(n-d)*(n-u)))
        right = glue(3, leaf(x,h*d*v), leaf(y,h*d*(n-v)))
        tree = glue(3,glue(3-r,left,right),leaf(y,t))
        if swap:  # Figure 5(b): rotate axes 1 and 2 before using finish().
            m,p,(s1,s2,s3) = tree
            tree = m,p,(s2,s1,s3)
        w = finish(tree)
        N,D,F = cleared(QQ(u,n),QQ(v,n),QQ(d,n),*params)
        check(D != G(0) and F == QQ(ell,n*n))
        check(w == coordinate(N/(2*D)) and w.x <= QQ(63,250))
        count += 1
        boundary += t == 0
        missing += d in (0,n)
    return count,boundary,missing


def weighted(p,q):
    # Only mass-weighted transverse components; no rotation or tensors.
    u = p[0]*a+q[0]*b
    m = p[0]+q[0]
    v = m**2/(p[0]/a+q[0]/b)
    for j in range(1,len(p)):
        l,r,t = p[j],q[2*j-1],q[2*j]
        u += (l+r)**2/(l/a+r/b)+t*b
        v += l*a+r*b
        m += l+r
        v = (m+t)**2/(m*m/v+t/b)
        m += t
    return coordinate((u+v)/(2*m))


def circle():
    # Symbolic variable here ranges over spectral parameters.
    s = symbols("s",real=True)
    x,y = -4+I,4+3*I
    m,c = (-22+46*I)/13,(244+3071*I)/485
    z = (2*x+3*y)/5-Rational(3,25)*(x-y)**2/(y+s*(x-y))
    w = (z-(m+c)/2)/(I*(c-m))
    k = Rational(19,60)
    check(cancel((w+k)*(conjugate(w)+k)-k*k-Rational(1,4)) == 0)
    check(cancel(w.subs(s,Rational(3,10))-I/2) == 0)
    check(cancel(w.subs(s,Rational(3,5))+I/2) == 0)
    check((-mid+a*QQ(2,5)+b*QQ(3,5))/normal == G(-80,37)/102)
    check((QQ(27517603,10**8)*60+19)**2 < 1261 < (QQ(27517604,10**8)*60+19)**2)


def reject(func, *args):
    try:
        func(*args)
    except ValueError as e:
        if func is prove:
            check(str(e) == "false at an admissible corner")
        return
    raise RuntimeError("bad input passed")


if __name__ == "__main__":
    circle()
    for p,q,h in cases:
        w = weighted(p,q)
        check(w == chain(p,q) == chain([2*x for x in p],[2*x for x in q]))
        check(w.x*10**9 > h)
    print("spectral circle, endpoints, direct weighted recursions and scaling passed")
    for swap in [False,True]:
        print("swapped:",swap,"cases, no coat, absent branch:",grid(10,swap))
    reject(chain,[2],[2])
    reject(chain,[2,0],[1,1,1])
    reject(chain,[2],[4,-1,0])
    reject(chain,[2,2],[2,-1,5])
    reject(join,4,pure(1,2),pure(2,3))
    reject(prove,(a,b,QQ(2,5)),QQ(2516,10000))
    reject(prove,(b,a,QQ(3,5)),QQ(107,1000))
    print("five malformed constructions and two false uniform bounds rejected")
