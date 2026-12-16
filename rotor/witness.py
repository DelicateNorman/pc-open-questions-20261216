"""Validated Taylor integration for the 19 positive controls, in x,y coordinates."""
from itertools import permutations, product
from flint import arb, ctx
from pathlib import Path

ctx.prec=156
pi=arb.pi()
N=23
H=arb(1)/32


def demand(b):
    if not b:
        raise ValueError("unverified")


def remainder():
    # Absolute bounds on Taylor coefficients scaled by H, at every real time.
    a=[arb(0),5*H]
    b=[arb(1)]
    for k in range(N):
        if k:
            b.append(sum(j*a[j]*b[k-j] for j in range(1,k+1))/k)
        a.append(4*H**2*b[k]/((k+1)*(k+2)))
    return arb(0,a[-1].upper()),arb(0,((N+1)*a[-1]/H).upper())


rz,rv=remainder()


def advance(state,step=H):
    x,y,p,q=state
    X,Y=[x,step*p],[y,step*q]
    # The three arguments are 2x, y-x and y+x.
    cs=[[],[],[]]
    sn=[[],[],[]]
    for k in range(N-1):
        for j,(A,B) in enumerate(((2,0),(-1,1),(1,1))):
            if k==0:
                s,c=(A*x+B*y).sin_cos()
            else:
                w=[i*(A*X[i]+B*Y[i]) for i in range(1,k+1)]
                s=sum(u*v for u,v in zip(w,reversed(cs[j])))/k
                c=-sum(u*v for u,v in zip(w,reversed(sn[j])))/k
            cs[j].append(c)
            sn[j].append(s)
        b=step*step/((k+1)*(k+2))
        X.append(b*(-sn[0][k]+(sn[1][k]-sn[2][k])/2))
        Y.append(-3*b*(sn[1][k]+sn[2][k])/2)
    def vel(A):
        return sum(j*t for j,t in enumerate(A))/step+rv
    return sum(X)+rz,sum(Y)+rz,vel(X),vel(Y)


def level(t):
    k=(t/(2*pi)).floor().unique_fmpz()
    demand(k is not None and t>2*pi*k and t<2*pi*(k+1))
    return int(k)


def side(i,j,n,sign):
    demand(0<i<2*n and 0<j<2*n)
    y=pi*i/(2*n)
    t=arb(j-n)/n
    s=sign*(arb(7)/2+2*y.cos()).sqrt()
    state=(arb(0),y,s*(1-t*t).sqrt(),s*arb(3).sqrt()*t)
    old=[0,0,0 if sign==1 else -1]
    word=""
    for k in range(288):
        for m in range(16):
            trial=advance(state,H/(2**m))
            x,y=trial[:2]
            now=list(map(level,(y-x,y+x,2*x)))
            if sum(abs(a-b) for a,b in zip(now,old))<=1:
                break
        else:
            raise ValueError("events unresolved")
        state=trial
        word+="".join(str(j+1) for j in range(3) if now[j]!=old[j])
        if len(word)==3:
            return word
        old=now
    raise ValueError("too few events")


def orbit(w):
    return {v.translate(str.maketrans("123","".join(p)))
            for v in (w,w[::-1]) for p in permutations("123")}


if __name__=="__main__":
    covered=set()
    for row in Path(__file__).with_name("seeds.txt").read_text().splitlines():
        target,i,j,n=row.split()
        args=tuple(map(int,[i,j,n]))
        w=side(*args,-1)[::-1]+"3"+side(*args,1)
        group=orbit(w)
        demand(min(group)==target)
        covered.update(group)
        print(target,w,len(group),flush=True)
    all7={"".join(p) for p in product("123",repeat=7)
          if all(x!=y for x,y in zip(p,p[1:]))}
    demand(covered==all7-orbit("1231231"))
    print("covered",len(covered),"missing",sorted(all7-covered))
