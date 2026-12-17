"""Exact reconstruction of a finite law on two lines. No external packages."""
from collections import defaultdict
from fractions import Fraction as Q
import json
import sys


def require(ok, why):
    if not ok:
        raise ValueError(why)


def num(x):
    require(type(x) in (int, str, Q), "expected integer or rational string")
    return Q(x)


def mul(B, x):
    return tuple(a*x[0]+b*x[1] for a,b in B)


def inverse(B):
    (a,b),(c,d) = B
    det = a*d-b*c
    require(det, "singular coordinates")
    return ((d/det,-b/det),(-c/det,a/det))


def read(data):
    kind = data["kind"]
    require(kind in ("axes","parallel"),"unknown layout")
    B = tuple(tuple(map(num,row)) for row in data["B"])
    C = inverse(B)
    c,d = map(num,data["center"])
    require((c>0 and d>0) if kind=="axes" else 0<d<1, "center")
    rho = num(data["rho"])
    require(rho>1,"rate")
    sites, m, X, loads = [],[],[],[]
    for a,b,p in data["law"]:
        s,t,p = map(num,(a,b,p))
        require(p>0,"nonpositive mass")
        require((s,t) not in sites,"repeated site")
        if kind=="axes":
            require(s*t==0 and min(s,t)>=0,"outside axes")
        else:
            require(t in (0,1),"outside parallels")
        sites.append((s,t))
        m.append(p)
        u,v = mul(C,(s-c,t-d))
        X.append((u,v))
        r,h = mul(B,(u,rho*v))
        loads.append((p*r,p*h))
    require(sum(m)==1,"not normalized")
    return kind,sites,m,X,rho,loads


def check(data, edges):
    kind,Z,m,X,rho,_ = read(data)
    target = [[p*u,p*rho*v] for p,(u,v) in zip(m,X)]
    for (i,j),w in edges.items():
        require(type(i) is type(j) is int and 0<=i<j<len(m),"edge index")
        require(num(w)>=0,"negative conductance")
        for k in (0,1):
            r = (X[i][k]-X[j][k])*num(w)
            target[i][k] -= r
            target[j][k] += r
    require(all(x==y==0 for x,y in target),"unbalanced")
    return tuple(sum(p*z[k]**2 for p,z in zip(m,X)) for k in (0,1))


def construct(data):
    kind,Z,m,X,rho,F = read(data)
    require(all(sum(row)==0 for row in zip(*F)), "mean")
    require(sum(p*u*v for p,(u,v) in zip(m,X))==0,"mixed moment")
    axes = kind=="axes"
    groups = []
    margins = []
    for k in (0,1):
        if axes:
            line = sorted((z[k],i) for i,z in enumerate(Z) if z[1-k]==0)
            row = [[i,-s*F[i][1-k]] for s,i in line if s>0]
        else:
            line = sorted((z[0],i) for i,z in enumerate(Z) if z[1]==k)
            row = [[i,(2*k-1)*F[i][1]] for _,i in line]
        require(all(a>=0 for _,a in row),"wrong transverse sign")
        groups.append(line)
        margins.append([[i,a] for i,a in reversed(row) if a])
    edges = defaultdict(Q)
    rem = [list(f) for f in F]

    def edge(i,j,w):
        require(w>=0,"tail obstruction")
        if not w:
            return
        edges[min(i,j),max(i,j)] += w
        for k in (0,1):
            diff = w*(Z[i][k]-Z[j][k])
            rem[i][k] -= diff
            rem[j][k] += diff

    left,right = margins
    while left and right:
        i,a = left[-1]
        j,b = right[-1]
        step = min(a,b)
        edge(i,j,step/(Z[i][0]*Z[j][1]) if axes else step)
        for L in (left,right):
            L[-1][1] -= step
            if not L[-1][1]:
                L.pop()
    require(not left and not right,"unequal margins")
    for k,line in enumerate(groups):
        for (s,i),(t,j) in zip(line,line[1:]):
            edge(i,j,-rem[i][k if axes else 0]/(t-s))
    check(data,edges)
    return dict(edges)


if __name__ == "__main__":
    with open(sys.argv[1]) as stream:
        cases = json.load(stream)
    for case in cases:
        try:
            edges = construct(case)
        except ValueError as exc:
            print(case["name"],"rejected:",exc)
            continue
        print(case["name"], "A B", *check(case,edges))
        print("edges", [(i,j,str(w)) for (i,j),w in sorted(edges.items())])
