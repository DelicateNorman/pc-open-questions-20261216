"""Three-site replacement with dependent marks. Small ring, integer weights."""
from itertools import permutations
from math import factorial, prod


def marginal_table(weights):
    return {(s,y):sum(t for x,t in enumerate(weights) if x&s==y)
            for s in range(8) for y in range(8) if y&s==y}


def priority(n,table):
    # Bit j of the mark at start i writes bit i+j mod n.
    out=[0]*(1<<n)
    for p in permutations(range(n)):
        assigned=[[] for _ in p]
        for x in range(n):
            j=min(range(3),key=lambda j:p[(x-j)%n])
            assigned[(x-j)%n].append((x,j))
        for w in range(1<<n):
            value=1
            for cells in assigned:
                mask=sum(1<<j for x,j in cells)
                data=sum((w>>x&1)<<j for x,j in cells)
                value*=table[mask,data]
            out[w]+=value
    return out


def master(n,weights,candidate):
    out=[-n*sum(weights)*p for p in candidate]
    for i in range(n):
        sites=[(i+j)%n for j in range(3)]
        bits=[sum((w>>j&1)<<x for j,x in enumerate(sites)) for w in range(8)]
        for x,c in enumerate(candidate):
            for y,t in zip(bits,weights):
                out[(x&~bits[7])|y]+=c*t
    return max(map(abs,out))


if __name__=="__main__":
    a=[2,1,3,4,5,1,3,2]
    b=marginal_table(a)
    # A false alternative: replace all three joint bits by separate marginals.
    wrong=[prod(b[1<<i,x&(1<<i)] for i in range(3)) for x in range(8)]
    for n in [4,5,6]:
        pi=priority(n,b)
        if min(pi)<=0 or sum(pi)!=factorial(n)*sum(a)**n:
            raise ValueError("nonpositive or wrong mass")
        e=master(n,a,pi)
        f=master(n,wrong,pi)
        if e or not f:
            raise ValueError("residual test failed")
        print("n",n,"true residual",e,"independent-mark substitution",f)
