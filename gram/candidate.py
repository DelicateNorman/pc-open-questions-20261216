"""Exact sufficient test of a proposed counterexample over Q(i). Requires SymPy."""
from itertools import product
from math import prod
from fractions import Fraction
from pathlib import Path
import json
import sys
import sympy as sp


def need(ok,why):
    if not ok:
        raise ValueError(why)


def rational(x):
    need(type(x) in (int,str),"expected integer or quoted rational")
    return sp.Rational(Fraction(x))


def scalar(x):
    if isinstance(x,list):
        need(len(x)==2,"expected [real, imaginary]")
        return rational(x[0])+sp.I*rational(x[1])
    return rational(x)


def matrix(a,n):
    need(type(a) is list and len(a)==n,"wrong matrix height")
    need(all(type(r) is list and len(r)==n for r in a),"wrong matrix width")
    return sp.Matrix([[scalar(x) for x in r] for r in a])


def positive(a,why):
    need(a==a.H,why+": not Hermitian")
    # Positive leading pivots / Hermitian Schur complements.
    while a.rows:
        x=a[0,0]
        need(x.is_positive is True,why+": nonpositive pivot")
        a=(a[1:,1:]-a[1:,0]*a[0,1:]/x).applyfunc(sp.expand)


def output(G,legs,msgs,i):
    # Input matrix indices are reversed in trace(G * tensor_product(messages)).
    # Writing the entries to (col,row) implements the output transpose.
    y=sp.zeros(legs[i])
    coords=list(product(*(range(n) for n in legs)))
    for r,c in G.todok():
        x,z=coords[r],coords[c]
        y[z[i],x[i]]+=G[r,c]*prod(M[z[j],x[j]] for j,M in enumerate(msgs) if j!=i)
    return y.applyfunc(sp.expand)


def check(data):
    need(type(data) is dict and set(data)=={"edges","sites","solutions"},"schema")
    edges,sites,solutions=(data[n] for n in ("edges","sites","solutions"))
    need(all(type(x) is list for x in (edges,sites,solutions)),"expected arrays")
    need(edges and len(solutions)==2,"need edges and two assignments")
    adj=[{} for site in sites]
    for edge in edges:
        need(type(edge) is list and len(edge)==3 and all(type(x) is int for x in edge),"edge")
        a,b,d=edge
        need(0<=a<b<len(adj) and d>=2 and b not in adj[a],"invalid or repeated edge")
        adj[a][b]=adj[b][a]=d
    for nbr in adj:
        need(1<=len(nbr)<=4,"degree")
    grams=[]
    for site,nbr in zip(sites,adj):
        need(type(site) is dict and set(site)=={"G","lower"},"site")
        G=matrix(site["G"],prod(nbr.values()))
        positive(G,"Gram")
        grams.append(G)
    states=[]
    for assignment in solutions:
        need(type(assignment) is list and len(assignment)==len(edges),"message count")
        state={}
        for (a,b,d),pair in zip(edges,assignment):
            need(type(pair) is list and len(pair)==2,"directed pair")
            for key,raw in zip(((a,b),(b,a)),pair):
                M=matrix(raw,d)
                positive(M,"message")
                need(M.trace()==1,"trace")
                state[key]=M
        for v,nbr in enumerate(adj):
            order=sorted(nbr)
            msgs=[state[u,v] for u in order]
            dims=[nbr[u] for u in order]
            for i,u in enumerate(order):
                y=output(grams[v],dims,msgs,i)
                need(y.trace().is_positive is True,"normalization")
                residual=(y-y.trace()*state[v,u]).applyfunc(sp.expand)
                need(residual==sp.zeros(dims[i]),"not fixed")
        states.append(state)
    need(states[0]!=states[1],"assignments coincide")
    for site,G in zip(sites,grams):
        scale=rational(site["lower"])
        need(scale>0,"lower scale")
        positive(G-scale*sp.eye(G.rows),"lower Gram bound")
        positive(5*scale*sp.eye(G.rows)-G,"upper Gram bound")
    return True


def unique(pairs):
    data=dict(pairs)
    need(len(data)==len(pairs),"duplicate key")
    return data


if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("usage: python3 -B candidate.py witness.json")
    check(json.loads(Path(sys.argv[1]).read_text(),object_pairs_hook=unique))
    print("Two distinct normalized BP fixed points with all Gram ratios < 5.")
