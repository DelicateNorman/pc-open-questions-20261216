"""Direct joint distributions vs separator minors and block entropy sums."""
from fractions import Fraction as Q
from itertools import product
from flint import arb, ctx

ctx.prec=160


def check(test):
    if not test:
        raise ValueError("verification failed")


def a(x):
    return arb(x.numerator)/x.denominator


def close(x,y):
    check(x.overlaps(y) and abs(x-y)<arb("1e-37"))


def law(start,edges,n):
    # Explicit hidden-path recursion, using integer masses with common denominator.
    size=len(start)
    den=sum(sum(m[0]) for m in edges)
    paths={():start}
    probs={():Q(1)}
    for k in range(1,n+1):
        ext={}
        for w,v in paths.items():
            for bit,m in enumerate(edges):
                u=[sum(v[i]*m[i][j] for i in range(size)) for j in range(size)]
                ext[w+(bit,)]=u
                probs[w+(bit,)]=Q(sum(u),sum(start)*den**k)
        paths=ext
    return probs


def run(start,edges):
    p=law(start,edges,11)
    words=lambda n:list(product((0,1),repeat=n))
    entropy=[sum(-a(p[w])*a(p[w]).log() for w in words(n) if p[w]) for n in range(12)]
    single=[2*entropy[k+1]-entropy[k]-entropy[k+2] for k in range(10)]
    omitted=count=0
    for n in range(7):
        for left,right in [(1,1),(2,1),(2,3)]:
            info=arb(0)
            for w in words(n):
                if not p[w]:
                    omitted+=1
                    continue
                count+=1
                tv=Q(0)
                minors=Q(0)
                for u,v in product(words(left),words(right)):
                    joint=p[u+w+v]
                    ref=p[u+w]*p[w+v]
                    if joint:
                        info+=a(joint)*a(joint*p[w]/ref).log()
                    tv+=abs(joint/p[w]-ref/p[w]**2)
                    minors+=abs(joint*p[w]-ref)
                check(tv*p[w]**2==minors)
                if left==right==1:
                    d=abs(p[(0,)+w+(0,)]*p[(1,)+w+(1,)]-p[(0,)+w+(1,)]*p[(1,)+w+(0,)])
                    check(4*d==minors)
            close(info,entropy[left+n]+entropy[n+right]-entropy[n]-entropy[left+n+right])
            close(info,sum(single[n+i+j] for i in range(left) for j in range(right)))
    print("rank model size",len(start),"positive cases",count,"null cases",omitted)


if __name__=="__main__":
    run([2,1],[[[1,0],[2,0]],[[0,1],[0,0]]])
    run([5,6,4],[[[3,1,0],[0,0,2],[0,1,0]],[[0,1,0],[1,2,0],[1,1,2]]])
