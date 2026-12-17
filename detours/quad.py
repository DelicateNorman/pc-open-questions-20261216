"""Check the first nonzero finite-volume coefficient without generating its templates."""
from itertools import combinations, permutations
from math import comb

from verify import edges, scores


def head(e):
    x,y,t=e
    return (x+(t=="E"),y+(t=="N"))


def d(e,f):
    x,y=head(e)
    return max(x-f[0],0)+max(y-f[1],0)


def value(order):
    return len(order)-sum(d(e,f) for e,f in zip(order,order[1:]))


def via_lists(config):
    ans=0
    for k in range(1,len(config)+1):
        ans=max(ans,max(value(z) for z in permutations(config,k)))
    return ans


def predicted(m):
    return 2*m*(comb(m+2,4)+2*comb(m+1,4)+comb(m,4))


if __name__=="__main__":
    for m in range(1,5):
        h=0
        for k in range(5):
            for marks in combinations(edges(m),k):
                u,v=scores(m,set(marks))
                if m<=2 or u>v:
                    assert via_lists(marks)==u
                if u>v:
                    assert (k,u,v)==(4,3,2)
                    assert sum(value(p)==3 for p in permutations(marks))==1
                    h+=1
        assert h==predicted(m)
        print("side",m,"strict",h,"of",comb(2*m*(m+1),4),"four-mark inputs")
