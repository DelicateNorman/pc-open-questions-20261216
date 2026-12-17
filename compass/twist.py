"""Exact formal coefficients on two coupled columns, not evidence of a limit."""
from collections import Counter


def atom(j, k, sign, N):
    # unit harmonic of theta_k-theta_j, with fixed endpoints
    return tuple(sign*((k == i)-(j == i)) for i in range(N))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def check(L, depth):
    # i=0,...,N-1 free spins, N lower face, N+1 upper face
    N = 2*(L-1)
    columns = [[N] + list(range(r,N,2)) + [N+1] for r in (0,1)]
    edges = [(j,k,1) for col in columns for j,k in zip(col,col[1:])]
    edges += [(i,i+1,0) for i in range(0,N,2)]
    harmonics = [(atom(j,k,s,N), s*(k==N+1), s*a)
                 for j,k,a in edges for s in [-1,1]]
    # First calculation: twist only the top face; track its integer flow q.
    flow = Counter({(N*(0,),0):1})
    curv = [0]
    for n in range(1,depth+1):
        nxt = Counter()
        for (m,q),c in flow.items():
            for b,w,_ in harmonics:
                z=add(b,m)
                if sum(map(abs,z)) <= 2*(depth-n):
                    nxt[z,q+w] += c
        flow=nxt
        curv.append(sum(q*q*c for (m,q),c in flow.items() if not any(m)))
    # Second calculation: integrate cosine and squared current insertions
    # against powers of the untwisted energy. Each harmonic has unit weight.
    zero = N*(0,)
    powers = Counter({zero:1})
    rhs = [0]*(depth+1)
    for m in range(depth):
        C = sum(a*a*powers[b] for b,_,a in harmonics)
        rhs[m+1] += (m+1)*C
        if m+2<=depth:
            # i^2=-1 in the square of the sine insertion.
            J2 = -sum(a*d*powers[add(b,c)] for b,_,a in harmonics
                      for c,_,d in harmonics)
            rhs[m+2] -= (m+1)*(m+2)*J2
        nxt=Counter()
        for z,v in powers.items():
            for b,_,_ in harmonics:
                nxt[add(b,z)]+=v
        powers=nxt
    assert [L*L*v for v in curv]==rhs
    assert any(curv) and not any(curv[:L])
    print("length", L, "orders 0 through",depth,"top flux moments", curv)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    check(2,12)
    check(3,8)
