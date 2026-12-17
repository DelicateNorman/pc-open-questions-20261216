"""Shifted Model II on small tori, two different integer enumerations.
Count dimer matchings by energy and compare raw links vs column masks."""
from collections import Counter
from functools import cache
from itertools import product


def direct(w,h):
    n=w*h
    edges = []
    for x,y in product(range(w),range(h)):
        i=x*h+y
        edges.append((i,((x+1)%w)*h+y,1))
        edges.append((i,x*h+(y+1)%h,2))
    adj = [[] for _ in range(n)]
    for i,j,k in edges:
        adj[min(i,j)].append((max(i,j),k))
    counts = Counter()
    occ = [-1]*n
    def rec(i,m):
        while i<n and occ[i]!=-1:
            i+=1
        if i==n:
            links=sum(occ[i]==occ[j]==3-k for i,j,k in edges)
            counts[n-2*m,n-links]+=1
            return
        occ[i]=0
        rec(i+1,m)
        for j,k in adj[i]:
            if occ[j]!=-1:
                continue
            occ[i]=occ[j]=k
            rec(i+1,m+1)
            occ[j]=-1
        occ[i]=-1
    rec(0,0)
    return counts


def subs(m):
    x=m
    while True:
        yield x
        if not x:
            break
        x=(x-1)&m


def columns(w,h, wrong=False):
    # Counts are indexed by (# vacancies, # sites minus # links).
    # At r=0 the q exponent is twice the second index.
    allbits = (1<<h)-1
    def up(x):
        return ((x<<1)&allbits)|(x>>(h-1))
    vertical = [x|up(x) for x in subs(allbits) if not (x&up(x))]
    if wrong:
        # Incorrectly ignore multiple vertical matchings of a full slice.
        vertical=sorted(set(vertical))
    @cache
    def transitions(mask,prev):
        rows=[]
        for v in vertical:
            if mask&v:
                continue
            for out in subs(allbits^mask^v):
                horiz=mask|out
                holes=(allbits^horiz^v).bit_count()
                cost=2*holes+(horiz^up(horiz)).bit_count()+(prev^v).bit_count()
                rows.append((out,v,holes,cost))
        return rows
    answer=Counter()
    for v in set(vertical):
        for mask in subs(allbits^v):
            tab=Counter({(mask,v,0,0):1})
            for k in range(w):
                dest=Counter()
                for (a,b,u,c),m in tab.items():
                    for out,vert,holes,cost in transitions(a,b):
                        if k==w-1 and (out,vert)!=(mask,v):
                            continue
                        dest[out,vert,u+holes,c+cost]+=m
                tab=dest
            for (a,b,u,c),m in tab.items():
                if c%2:
                    raise ArithmeticError("odd shifted energy")
                answer[u,c//2]+=m
    return answer


def gen(h):
    # Enumeration with a single defect in two open columns:
    # incoming occupied bits cannot touch that defect
    mask=(1<<h)-1
    for length in [1,2]:
        actual=Counter()
        ideal=Counter()
        for start in range(2**h):
            for r in range(h-length+1):
                defect=((1<<length)-1)<<r
                for k in [0,1]:
                    x=start
                    for col in [0,1]:
                        occupied=defect if col==k else 0
                        if x&occupied:
                            break
                        x=mask^(x|occupied)
                    else:
                        actual[start,x]+=1
                if length==1 or (start&defect) in (0,defect):
                    ideal[start,start^defect]+=1
        if actual!=ideal:
            raise ArithmeticError("pair operator")
        print(h,length,len(actual),end='; ')
    print()


if __name__=='__main__':
    for w,h in [(4,3),(4,4),(5,3),(6,3)]:
        a=direct(w,h)
        b=columns(w,h)
        if a!=b:
            raise ArithmeticError((w,h,list((a-b).items())[:6]))
        if (w,h)==(4,4):
            if a==columns(w,h,wrong=True):
                raise ArithmeticError("deduplication error not detected")
            print('rejected: deleting the second fully vertical matching')
        print('periodic',w,h,'counts',sum(a.values()),'coefficients',len(a),'zero shift',a[0,0],flush=True)
    for h in [2,3,6,9,12]:
        gen(h)
