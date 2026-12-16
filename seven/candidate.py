"""Check exact two-mode Fock amplitudes for loss of at most seven photons.

python3 candidate.py file.json     # try N=47 or N=48
python3 candidate.py               # run controls
A coefficient [w,x,y,s] stands for (x+i*y)*sqrt(s) on |N-w,w>.
The sparse lists in words may have different norms; the test normalizes them.
"""
import json
from fractions import Fraction
from math import comb, factorial, isqrt
import sys

def norm(c):
    return sum((x*x+y*y)*s for x,y,s in c.values())

def lose(c,n,t,i):
    # annihilate i photons from the second mode, t-i from the first
    out={}
    for w,(x,y,s) in c.items():
        if w>=i and n-w>=t-i:
            weight=factorial(w)//factorial(w-i)
            weight*=factorial(n-w)//factorial(n-w-t+i)
            out[w-i]=(x,y,s*weight)
    return out

def zero(terms):
    # Group rational multiples of the same radical. With representative
    # sqrt(k), the multiplier for sqrt(r) is sqrt(r*k)/k.
    parts={}
    for left,right,mul in terms:
        for w in left.keys() & right.keys():
            a,b,s=left[w]
            x,y,t=right[w]
            r=s*t
            for k in parts:
                h=isqrt(r*k)
                if h*h==r*k:break
            else:
                k=h=r
                parts[k]=[0,0]
            parts[k][0]+=Fraction(h*mul,k)*(a*x+b*y)
            parts[k][1]+=Fraction(h*mul,k)*(a*y-b*x)
    return all(x==y==0 for x,y in parts.values())

def validate(obj,targets=(47,48)):
    if type(obj)!=dict or obj.keys()!={'N','words'}:raise ValueError('expected N, words')
    n=obj['N']
    if type(n)!=int or n not in targets:raise ValueError('N outside target')
    rows=obj['words']
    if type(rows)!=list or len(rows)!=2:raise ValueError('need two words')
    pair=[]
    for row in rows:
        if type(row)!=list or not 1<=len(row)<=n+1:raise ValueError('bad word length')
        v={}
        for item in row:
            if type(item)!=list or len(item)!=4 or any(type(t)!=int or t.bit_length()>512 for t in item):
                raise ValueError('bad integer fields')
            w,x,y,s=item
            if not 0<=w<=n or w in v or s<=0 or not (x or y):raise ValueError('bad weight or radical')
            v[w]=(x,y,s)
        pair.append(v)
    a,b=pair
    aa,bb=norm(a),norm(b)
    for t in range(8):
        A=[lose(a,n,t,i) for i in range(t+1)]
        B=[lose(b,n,t,i) for i in range(t+1)]
        for i in range(t+1):
            for j in range(t+1):
                if not zero([(A[i],B[j],1)]):raise ValueError(('cross',t,i,j))
                if not zero([(A[i],A[j],bb),(B[i],B[j],-aa)]):
                    raise ValueError(('diagonal mismatch',t,i,j))
    return True

def strict_object(rows):
    if len(dict(rows))!=len(rows):raise ValueError('duplicate key')
    return dict(rows)

def controls():
    from copy import deepcopy
    # The spaced binomial code. Give one word a different phase and scale.
    words=[[[8*i,0 if j else 1,3*j,comb(8,i)] for i in range(j,9,2)] for j in range(2)]
    good={'N':64,'words':words}
    validate(good,(64,))
    # Mix logical words. Their supports now coincide and off-diagonal
    # overlaps must cancel between distinct nonzero amplitudes.
    plus=[[8*i,1,0,comb(8,i)] for i in range(9)]
    minus=[[8*i,0,(-1)**i,comb(8,i)] for i in range(9)]
    validate({'N':64,'words':[plus,minus]},(64,))
    bad=deepcopy(good)
    bad['words'][0][0][3]+=1
    near=deepcopy(good)
    for row in near['words']:
        for amp in row:
            amp[1]*=10**80
            amp[2]*=10**80
    near['words'][0][0][1]+=1
    # Equal diagonal moments through degree seven do not suffice:
    # shrinking the spacing to six produces a cross term at order six.
    compressed={'N':48,'words':[[[6*i,1,0,comb(8,i)] for i in range(j,9,2)] for j in (0,1)]}
    try:validate(compressed)
    except ValueError as ex:
        if ex.args[0][:2]!=('cross',6):raise
        print('expected rejection',ex)
    else:raise AssertionError('missed off-diagonal loss term')
    for case in [bad,near,{'N':64,'words':[plus,plus]},
                 {'N':47,'words':[[[0,1,0,1]],[[47,1,0,1]]]},
                 {'N':48,'words':[[[0,1,0,1],[48,1,0,1]],[[24,1,0,1]]]},
                 {'N':47,'words':[[[1,1,0,1],[1,1,0,1]],[[2,1,0,1]]]},
                 {'N':48,'words':[[],[]]}]:
        try:validate(case,(47,48,64))
        except ValueError as ex:print('expected rejection',ex)
        else:raise AssertionError('false positive')
    print('two valid controls and eight rejections passed')

if __name__=='__main__':
    if len(sys.argv)==1:controls()
    elif len(sys.argv)==2:
        with open(sys.argv[1]) as f:c=json.load(f,object_pairs_hook=strict_object)
        validate(c)
        print('PASS: seven-loss code at N =',c['N'])
    else:raise SystemExit('expected at most one JSON path')
