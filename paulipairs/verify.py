"""Exact sufficient certificate for a four-qubit counterexample.

Inputs and proof: verifier.md. Basis X^a Z^b, label a + 16 b.
Words are kept scaled by positive integers; tests never use roundoff.
"""
import json
import sys
from functools import cache
from pathlib import Path


def parity(x):
    return x.bit_count()&1


def anticommutes(x,y):
    return parity(((x>>4)&y)^((y>>4)&x))


def add(d,p,t,c,half):
    # Normalize a power modulo the sole relation zeta^half=-1.
    q,t=divmod(t,half)
    if q&1:
        c=-c
    key=p,t
    c+=d.get(key,0)
    if c:
        d[key]=c
    else:
        d.pop(key,None)


def mul(a,b,half):
    d={}
    for (p,t),c in a.items():
        for (q,u),v in b.items():
            w=-c if parity((p>>4)&q) else c
            add(d,p^q,t+u,w*v,half)
    return d


def adj(a,half):
    d={}
    for (p,t),c in a.items():
        add(d,p,-t,-c if parity((p>>4)&p) else c,half)
    return d


def basis_words(g,half):
    for i,a in enumerate(g):
        if a!=adj(a,half) or mul(a,a,half)!={(0,0):256}:
            raise ValueError("not a Hermitian involution")
        for j,b in enumerate(g[:i]):
            lhs=mul(a,b,half)
            rhs=mul(b,a,half)
            if anticommutes(1<<i,1<<j):
                rhs={k:-v for k,v in rhs.items()}
            if lhs!=rhs:
                raise ValueError("wrong Pauli relations")
    words=[{(0,0):1}]
    for a in g:
        words=words+[mul(x,a,half) for x in words]
        if any(len(x)>256 for x in words):
            raise ValueError("word outside sparse format")
    return words


def extend(S,b):
    return S|{p^b for p in S}


@cache
def lags():
    perp=[{y for y in range(1,256) if not anticommutes(x,y)} for x in range(256)]
    sets={frozenset({0}):()}
    for _ in range(4):
        new={}
        for S,B in sets.items():
            candidates=perp[0].intersection(*(perp[b] for b in B))-S
            while candidates:
                x=min(candidates)
                T=extend(S,x)
                new.setdefault(T,B+(x,))
                candidates.difference_update(T)
        sets=new
    return sets

def common(words):
    supports=[{p for p,t in w} for w in words]
    ls=lags()
    if len(ls)!=2295:
        raise ArithmeticError("lagrangian census")
    for B in ls.values():
        T=set().union(*(supports[b] for b in B))
        if not any(anticommutes(x,y) for x in T for y in T):
            return B
    return None


def flags_ok(words,flags,half):
    # A single flag for each nonzero word. Check its entire nested chain.
    if type(flags) is not list or len(flags)!=255:
        raise ValueError("expected 255 flags")
    for v,F in enumerate(flags,1):
        if type(F) is not list or len(F)!=4:
            raise ValueError("flag length")
        S={0}
        h=words[v]
        j=adj(h,half)
        for b in F:
            if type(b) is not int or not 1<=b<=255 or b in S or any(
                    anticommutes(b,p) for p in S):
                raise ValueError("dependent or noncommuting flag")
            S=extend(S,b)
        S={0}
        for b in F:
            S=extend(S,b)
            image=mul(mul(h,{(b,0):1},half),j,half)
            if not image or any(p not in S for p,t in image):
                raise ValueError(f"flag fails on word {v}")


def parse(case):
    if type(case) is not dict or set(case)!={"m","images","flags"}:
        raise ValueError("fields")
    m=case["m"]
    if type(m) is not int or not 3<=m<=103:
        raise ValueError("root exponent")
    M=2**m
    images=case["images"]
    if type(images) is not list or len(images)!=8:
        raise ValueError("expected eight images")
    g=[]
    for entries in images:
        if type(entries) is not list or not 1<=len(entries)<=256:
            raise ValueError("image size")
        a={}
        for row in entries:
            if type(row) is not list or len(row)!=3 or any(type(x) is not int for x in row):
                raise ValueError("integer triples")
            p,t,c=row
            if not (0<=p<256 and 0<=t<M//2 and 1<=abs(c)<=16) or (p,t) in a:
                raise ValueError("noncanonical term")
            a[p,t]=c
        g.append(a)
    return g,M//2


def verify(case):
    g,half=parse(case)
    words=basis_words(g,half)
    B=common(words)
    if B is not None:
        raise ValueError(f"generalized semi-Clifford; input label basis {B}")
    flags_ok(words,case["flags"],half)


def distinct(pairs):
    if len(dict(pairs))!=len(pairs):
        raise ValueError("duplicate field")
    return dict(pairs)


if __name__=="__main__":
    if len(sys.argv)!=2:
        sys.exit("usage: verify.py candidate.json")
    try:
        verify(json.loads(Path(sys.argv[1]).read_text(),object_pairs_hook=distinct))
    except (ValueError, ArithmeticError, OSError) as err:
        sys.exit("not certified: "+str(err))
    print("Four-qubit counterexample certified by Pauli images and flags.")
