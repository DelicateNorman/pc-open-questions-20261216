"""Formal words reduced only by projection, star and zero relations."""
from collections import Counter


def reduce(word):
    seq = []
    for x in word:
        x %= 5
        if seq:
            if (x-seq[-1]) % 5 in (2, 3):
                return None
            if x == seq[-1]:
                continue
        seq.append(x)
    return tuple(seq)


def poly(*pairs):
    out = Counter()
    for w, c in pairs:
        key = reduce(w)
        if key is not None:
            out[key] += c
    return {k:v for k,v in out.items() if v}


def sumof(*p):
    return poly(*(pair for a in p for pair in a.items()))


def negative(a):
    return {k:-v for k,v in a.items()}


def product(*p):
    out = {():1}
    for factor in p:
        out = poly(*((x+y, c*d) for x,c in out.items() for y,d in factor.items()))
    return out


def inner(a,b):
    return product({w[::-1]:c for w,c in a.items()},b)


def P(i):
    return {(i % 5,):1}


I = {():1}
D = sumof(*(P(i) for i in range(5)), negative(I), negative(I))


def Q(i):
    return sumof(I, negative(P(i-1)), negative(P(i+1)))


def comm(i,j):
    return sumof(product(P(i),P(j)), negative(product(P(j),P(i))))


def edge(i,j):
    # Return physical chord index for an unordered pair in chord order.
    for k in (i,j):
        if {k%5,(k+1)%5}=={i%5,j%5}:
            return 2*k%5
    raise ValueError("not an edge")


def check(i):
    assert product(P(i),D,P(i+1)) == {}
    assert product(P(i),D,P(i)) == negative(product(P(i),Q(i),Q(i),P(i)))
    assert product(P(i),D,P(i+2)) == product(P(i),P(i+1),P(i+2))
    for a in (1,-1):
        for b in (1,-1):
            x, y = product(P(i),P(i+a)), product(P(i+2),P(i+2+b))
            u, v = product(Q(i),x), product(Q(i+2),y)
            l, r = product(P(i-1),x), product(P(i+3),y)
            dx = product(sumof(I,negative(P(i+a))),x)
            dy = product(sumof(I,negative(P(i+2+b))),y)
            assert dx == product(comm(i,i+a),P(i+a))
            assert dy == product(comm(i+2,i+2+b),P(i+2+b))
            scores = edge(i,i+a), edge(i+2,i+2+b)
            if a==1 and b==-1:
                assert l == product(comm(i-1,i),P(i+1))
                assert r == product(comm(i+3,i+2),P(i+1))
                scores = edge(i-1,i), edge(i+3,i+2)
                target = sumof(negative(inner(u,v)),inner(l,r))
            elif a==-1 and b==1:
                assert product(P(i+1),x) == product(P(i+1),dx)
                assert product(P(i+1),y) == product(P(i+1),dy)
                target = inner(product(P(i+1),x),product(P(i+1),y))
            else:
                target = negative(inner(dx,dy))
            assert inner(x,product(D,y)) == target
            assert (scores[0]-scores[1])%5 in (1,4)


if __name__ == "__main__":
    for i in range(5):
        check(i)
    print("15 block identities plus 20 directed cross identities checked in words")
    print("All 20 score pairs checked against the physical crossing rule")
