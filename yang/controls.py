"""Independent determinant check, exact signs and boundary controls."""
from itertools import combinations
from math import factorial as fac
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import json
from verify import judge,evaluate,shape,wedge

def pairs(m,a):
    return [[[z for p in i for z in (2*p,2*p+1)],1,0] for i in combinations(range(m),a)]

def binom(m,a):
    return fac(m)//(fac(a)*fac(m-a))

def cross(data):
    m,X,Y=data
    a,b=map(lambda rows:len(rows[0][0])//2,(X,Y))
    c=m-a-b
    # Accumulate the coefficient of each output determinant by applying
    # creation operators, starting with Y and adding X from right to left.
    out={}
    for J,u,v in Y:
        mask=sum(1<<i for i in J)
        for I,r,s in X:
            t,sign=mask,1
            for i in reversed(I):
                bit=1<<i
                if bit&t:
                    break
                if (t%(bit)).bit_count()%2:
                    sign=-sign
                t+=bit
            else:
                x,y=out.get(t,(0,0))
                out[t]=x+sign*(u*r-v*s),y+sign*(v*r+u*s)
    _,x=shape(X,m)
    _,y=shape(Y,m)
    got={sum(1<<i for i in k):z for k,z in wedge(x,y).items()}
    assert got==out
    def norm(rows):
        return sum(abs(j)**2+abs(k)**2 for _,j,k in rows)
    val=Q(sum(x*x+y*y for x,y in out.values()),norm(X)*norm(Y))
    ref=Q((fac(m)//(fac(a)*fac(b)*fac(c)))**2,
          binom(m,a)*binom(m,b)*binom(m,c))
    assert evaluate(data)==(val,ref)
    assert judge(json.dumps(data))[0]==(val>ref)
    return val,ref

def main():
    # Include both unequal and equal degrees and the solved two-form case.
    rng=Random(1963)
    count=0
    for m in range(3,10):
        for a in range(1,m-1):
            for b in range(1,m-a):
                X,Y=pairs(m,a),pairs(m,b)
                val,ref=cross([m,X,Y])
                assert val==ref
                def rnd(size):
                    support=list(combinations(range(2*m),2*size))
                    return [[list(t),rng.randrange(-9,10),rng.choice([-9,-1,2,4])]
                            for t in rng.sample(support,min(17,len(support)))]
                val,ref=cross([m,rnd(a),rnd(b)])
                assert val<=ref
                count+=1
    print(count,'Yang controls and as many random complex pairs matched')

    x=pairs(6,2)
    saved=json.loads(Path(__file__).with_name('paired.json').read_text())
    assert saved==[6,x,x]
    assert cross(saved)==(Q(12,5),Q(12,5))
    # Two disjoint blocks of three pairs, uniform support across the cut.
    y=[row for row in x if row[0][0]<6<=row[0][-1]]
    z=[x[j] for j in (0,9,14)]
    # Use actual wedge norms, which need not be the square of a cubic overlap.
    print('two other supports:',cross([6,y,y]),cross([6,z,z]))
    u=pairs(3,1)[:2]
    v=[[[0,1],0,1],[[2,3],0,-1]]
    assert cross([3,u,v])[0]==0
    # A change of one part in 10^35 must not be rounded to equality.
    w=[[I,10**35,0] for I,_,_ in x]
    w[0][2]=1
    val,bound=cross([6,w,x])
    assert 0<bound-val<Q(1,10**69) and float(bound)==float(val)
    print('exact small deficit:',bound-val)
    bad=[[],[6,x,[]],[4,x,x],[4.0,x,x],[6,x+x,x],[6,x+[u[0]],x]]
    for i in ([0,1,2],[0,1,2,2],[1,0,2,3],[-1,0,1,2],[0,1,2,12],[False,1,2,3]):
        bad.append([6,[[i,1,1]],x])
    for r,s in ((1.,0),(True,0),(0,0),('0',2)):
        bad.append([6,[[[0,1,2,3],r,s]],x])
    bad.append([4,pairs(4,2),pairs(4,2)])
    for arg in bad:
        try:
            judge(json.dumps(arg))
        except ValueError:
            continue
        raise AssertionError(arg)
    print('cancellation verified;',len(bad),'invalid candidates rejected')

if __name__=='__main__':
    main()
