"""Stress-test the contour accounting independently of the energy rewrite."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

n,R = 12,4
sites = list(product(range(n),repeat=2))
rng = Random(70248)


def move(x,a,d=1):
    y=list(x)
    y[a]=(x[a]+d)%n
    return tuple(y)


def neighbors(s):
    return [move(s,a,d) for a in [0,1] for d in [-1,1]]


def borders(labels):
    # Primal positive bonds as edge IDs. Index each dual vertex by the
    # bottom-left corner of the primal square it crosses.
    incidence=defaultdict(set)
    keys={}
    for x,a in product(sites,[0,1]):
        y=move(x,a)
        if labels[x]==labels[y] and labels[x]!='U':
            continue
        keys[x,a]=(x,move(x,1-a,-1))
        for p in keys[x,a]:
            incidence[p].add((x,a))
    rest=set(keys)
    groups=[]
    while rest:
        group=set()
        stack=[rest.pop()]
        while stack:
            e=stack.pop()
            group.add(e)
            for p in keys[e]:
                more=incidence[p]&rest
                stack.extend(more)
                rest.difference_update(more)
        groups.append(group)
    return groups


def verify(matching,stats):
    label=dict.fromkeys(sites,'U')
    for x,a in matching:
        y=move(x,a)
        if label[x]!='U' or label[y]!='U':
            raise ValueError("overlap")
        label[x]=label[y]='HV'[a]
    links=sum(label[x]==label[move(x,a)]=='VH'[a]
              for x,a in product(sites,[0,1]))
    # At r=2 use the raw chemical and link energies.
    cost=4*n*n-4*len(matching)-2*links
    back=label.copy()
    large=set()
    pairs=[]
    small=0
    for group in borders(label):
        l=len(group)
        if l>=7:
            large.update(group)
            continue
        if l not in (4,6):
            raise ValueError("short component")
        # Interior determined from intercepted primal bond incidences.
        counts=Counter(x for z,a in group for x in (z,move(z,a)))
        inside={x for x in counts if counts[x]>=3}
        if len(inside)!=l//2-1:
            raise ValueError("interior geometry")

        ring={move(move(x,0,i),1,j) for x in inside
              for i,j in product([-1,0,1],repeat=2)}-inside
        palette={label[x] for x in ring}
        if len(palette)!=1 or 'U' in palette:
            raise ValueError("nonuniform ring")
        bg=palette.pop()
        for x in inside:
            back[x]=bg
        if l==6:
            if not any({x,move(x,a)}==inside for x,a in matching):
                raise ValueError("not one dimer")
            pairs.append(inside)
        elif label[next(iter(inside))]!='U':
            raise ValueError("not a vacancy")
        small+=1
        stats[l]+=1
    restored=set().union(*borders(back))
    if restored!=large or cost<6*small+len(large):
        raise ValueError("skeleton charge")
    if not large and cost!=6*small:
        raise ValueError("isolated defect cost")
    owned={}
    runs=0
    for a in (0,1):
        for base in range(0,n,R):
            good=[]
            for i in range(n):
                col=[(i,j) if a==0 else (j,i) for j in range(base,base+R)]
                ok=all(back[z]=='HV'[a] for z in col)
                good.append(ok)
                if ok:
                    for z in col:
                        owned[z]=(a,base)
            runs+=int(all(good))+sum(g and not good[i-1] for i,g in enumerate(good))
    if len(sites)-len(owned)>2*R*len(large) or runs>2*n//R+2*len(large):
        raise ValueError("strips")
    for u,v in pairs:
        if u not in owned or v not in owned:
            stats['miss']+=1
        elif owned[u]!=owned[v]:
            if not any((u[i]%R,v[i]%R) in [(0,R-1),(R-1,0)] for i in (0,1)):
                raise ValueError("unaccounted crossing")
            stats['cross']+=1
        else:
            stats['inside']+=1
    stats['bodies']+=1


def run():
    stats=Counter()
    # Background with a vertical pair in two distant columns and two
    # vacant sites in a third row. Add local disturbances and axis swaps.
    for offset in range(n):
        holes={offset,(offset+1)%n,(offset+4)%n}
        tile=[((x,y),0) for y in range(n)
              for x in ([1,3,5,8,10] if y in holes else range(0,n,2))]
        tile += [((x,offset),1) for x in (0,7)]
        for trial in range(20):
            z=tile.copy()
            if trial:
                for _ in range(rng.randrange(1,9)):
                    z.pop(rng.randrange(len(z)))
            for a in [0,1]:
                verify([(x if a==0 else x[::-1],d^a) for x,d in z],stats)
    for t in range(60):
        used=set()
        sample=[]
        edges=list(product(sites,[0,1]))
        rng.shuffle(edges)
        for x,a in edges:
            y=move(x,a)
            if x not in used and y not in used:
                sample.append((x,a))
                used.update([x,y])
        verify(sample,stats)
    verify([],stats)
    if not all(stats[x] for x in (4,6,'cross','inside','miss')):
        raise ValueError("missing exercise")
    print("contour and strip controls:",dict(stats))


if __name__=='__main__':
    run()
