"""Generate finite density examples from the reversed tree formula; check by Arb."""
import copy
import json
import mpmath as m
from finite import roots, tree
from certify import check, unique
m.mp.dps=105

def example(n,length,y,tau):
    L,z,t=[m.mpf(a)/b for a,b in (length,y,tau)]
    X=[roots(n,L,p) for p in range(n)]
    E=[sum(a*a for a in x) for x in X]
    w=[m.exp(1j*(2*m.pi*p*(z/L+m.mpf('.5'))-e*t)) for p,e in enumerate(E)]
    v=1+sum(2*L*tree(X[r],X[p],L)*m.re(w[p]*m.conj(w[r]))/(n*n)
            for p in range(n) for r in range(p+1,n))
    k=int(m.nint(v*10**12))
    return dict(N=n,Lambda=length,y=y,tau=tau,lo=k-1,hi=k+1,
                roots=[[int(m.nint(a*10**64)) for a in x] for x in X])

def negative(e):
    for key,value in [('N',True),('N',1),('N',13),('Lambda',[0,1]),('Lambda',[1,0]),
                      ('Lambda',[1,2]),('tau',[-1,1]),('tau',[0,1]),('y',[0,1]),
                      ('hi',e['hi']+100),('lo',False),('lo',e['hi']),('other',42)]:
        yield {**e,key:value}
    yield {**e,'lo':e['lo']+10,'hi':e['hi']+10}
    for key in e:
        d=copy.deepcopy(e)
        del d[key]
        yield d
    for change in range(6):
        d=copy.deepcopy(e)
        x=d['roots']
        if change==0:x[0][1]+=10**24
        if change==1:x[2].reverse()
        if change==2:x[0]=x[1]
        if change==3:x.pop()
        if change==4:x[0].pop()
        if change==5:x[1][0]=1.5
        yield d

if __name__=='__main__':
    for n,L,y,t in [(2,[1,20],[0,1],[0,1]),(3,[5,1],[1,5],[0,1]),
                    (4,[20,1],[0,1],[0,1]),(6,[1,2],[1,7],[3,2]),(7,[20,1],[2,1],[1,2])]:
        e=example(n,L,y,t)
        print(n,L,y,t,check(e).str(22))
    with open('sample.json','w') as f:
        json.dump(e,f,indent=2)
        f.write('\n')
    count=0
    for ex in negative(e):
        try:check(ex)
        except ValueError:count+=1
        else:raise RuntimeError("accepted bad example")
    try:json.loads('{"N":2,"N":3}',object_pairs_hook=unique)
    except ValueError:count+=1
    else:raise RuntimeError("accepted duplicate key")
    print('invalid cases rejected',count)
