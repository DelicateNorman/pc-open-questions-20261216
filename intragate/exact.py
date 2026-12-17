"""Independent integer calculations of the two-copy ratio on finite open strips."""
from itertools import product
from fractions import Fraction as F
from collections import defaultdict
from strip import build, top, outside

def bridge(D):
    # Wg * G_D * Wg, with common factors cleared.
    n=D*D
    return (D*D*(n*n+1)-2*n*D, D*(n*n+1)-2*n*D*D)

def contract(edges,pins):
    """Sum all spins not pinned, by eliminating the earliest free spin."""
    factors=[]
    free=set()
    for u,v,same,diff in edges:
        sites=tuple(dict.fromkeys(i for i in (u,v) if i not in pins))
        table={}
        for bits in product(range(2),repeat=len(sites)):
            val=dict(zip(sites,bits))
            val.update(pins)
            table[bits]=same if val[u]==val[v] else diff
        factors.append((sites,table))
        free.update(sites)
    for z in sorted(free,key=lambda q:(q[-1],q[0],q[1])):
        active=[f for f in factors if z in f[0]]
        factors=[f for f in factors if z not in f[0]]
        sites=tuple(sorted(set(i for a,_ in active for i in a if i!=z)))
        table={}
        for bits in product(range(2),repeat=len(sites)):
            val=dict(zip(sites,bits))
            total=0
            for spin in (0,1):
                val[z]=spin
                term=1
                for a,m in active:
                    term*=m[tuple(val[i] for i in a)]
                total+=term
            table[bits]=total
        factors.append((sites,table))
    value=1
    for sites,m in factors:
        assert not sites
        value*=m[()]
    return value

def ratios(L,T,D,gaussian=False,omit_idle=False):
    edges,q=build(L,T)
    primal=[]
    dual=[]
    for u,v,x,y,kind in edges:
        if omit_idle and kind=='wire' and v[-1]-u[-1]>1:continue
        w,b=bridge(D) if kind=='bridge' and not gaussian else (D,1)
        primal.append((u,v,w,b))
        dual.append((x,y,w+b,w-b))  # tanh coupling = b/w
    def pin(m):
        return {top(i):int(i<=m) for i in range(1,L+1)}
    R=F(contract(primal,pin(L//2)),contract(primal,pin(0)))
    if q==outside:
        return R,F(1)  # one layer with no gate crossing the cut: self-correlation
    p=contract(dual,{outside:0,q:0})
    n=contract(dual,{outside:0,q:1})
    return R,F(p-n,p+n)

def twirl(L,T,D,m):
    """Backward swap evolution via symmetric and antisymmetric projector traces.
    Returns the actual second moment including all scalar factors."""
    n=D**2
    coeff={}
    for j in range(3):
        a,b=D**(4-j),D**(2+j)
        plus=F((a+b)*D*(D+1),(n*(n+1))**2)
        minus=F((a-b)*D*(D-1),(n*(n-1))**2)
        coeff[j]=((plus+minus)/2,(plus-minus)/2)
    dist={(1<<m)-1:F(1)}
    for t in range(T,0,-1):
        for i in range(0 if t%2 else 1,L-1,2):
            mask=3<<i
            nxt=defaultdict(F)
            for state,w in dist.items():
                c,e=coeff[(state&mask).bit_count()]
                nxt[state&~mask]+=w*c
                nxt[state|mask]+=w*e
            dist=nxt
    return sum(dist.values())

if __name__=='__main__':
    count=bad_idle=bad_gauss=0
    for L in [2,4,6,8]:
        for T in sorted({1,2,3,2*L}):
            for D in [2,3]:
                a,b=ratios(L,T,D)
                N2=twirl(L,T,D,0)
                c=twirl(L,T,D,L//2)/N2
                assert a==b==c,(L,T,D,a,b,c)
                if L==2:
                    assert a==F(2*D,D*D+1)
                    assert N2==F(D+1,D*(D*D+1))**((T+1)//2)
                if T==2*L:
                    print('L D',L,D,'weighted purity',float(a))
                if L<=6:
                    bad_idle+=int(a!=ratios(L,T,D,omit_idle=True)[0])
                    bad_gauss+=int(a!=ratios(L,T,D,gaussian=True)[0])
                count+=1
    assert min(bad_idle,bad_gauss)>0
    print('exact agreements',count,'distinguished dropped idle edges',bad_idle,'Gaussian bridge',bad_gauss)
