"""Cross-check calculated determinants and altered Taylor certificates."""
from copy import deepcopy
from json import dump,loads
from fractions import Fraction as Q
from jet import verify,det,matrix,unique
import sympy as s
from curve import x,z,grad,rot,lap,S1,S2,P,by_curve,leading

def to_terms(f,order):
    return [[i,j,int(v.p),int(v.q)] for (i,j),v in s.Poly(f,x,z,domain=s.QQ).terms()
            if i+j<=order and v]
def fraction(q):
    r=s.Rational(q)
    return [int(r.p),int(r.q)]

def case(S,P,nu,kappa,axis=False):
    t=kappa*lap(S)-rot(grad(P)).dot(grad(S))
    val=by_curve(S,P,nu,kappa,axis)
    return dict(nu=fraction(nu),kappa=fraction(kappa),S=to_terms(S,11),St=to_terms(t,9),
                det=fraction(val))

def altered(r):
    for k in r:
        d=deepcopy(r)
        del d[k]
        yield d
    for k,v in [('nu',[0,1]),('kappa',[-1,1]),('nu',[True,1]),('kappa',[1,0]),
                ('det',[0,1]),('S',[]),('St',[]),('extra',3),('det',[1.0,1]),
                ('S',[[12,0,1,1]]),('St',[[1,9,1,1]])]:
        yield {**r,k:v}
    for key in ['S','St']:
        d=deepcopy(r)
        d[key].append(d[key][0])
        yield d
    yield {**r,'det':[-r['det'][0],1]}
    yield {**r,'det':[r['det'][0]+1,1]}
    yield {**r,'S':[[0,1,1,1]],'St':[]}
    yield {**r,'S':[[2,0,1,1],[0,2,-1,1]]}
    yield {**r,'St':[[i,j,-a,b] for i,j,a,b in r['St']]}

if __name__=='__main__':
    passed=0
    for i,S in enumerate([S1,S2]):
        D,E=leading(S)
        for nu,kappa in [(1,1),(2,3),(1,6)]:
            vals=[]
            for m in [-1,0,1]:
                obj=case(S,m*P,nu,kappa)
                value=Q(*obj['det'])
                if value:
                    assert verify(obj)==value
                    passed+=1
                else:
                    from jet import jet
                    assert det(matrix(jet(obj['S'],11),jet(obj['St'],9),Q(nu),Q(kappa)))==0
                vals.append(value)
                if i==0 and m==nu==kappa==1:sample=obj
            assert (vals[0]+vals[2]-2*vals[1])/2==-2*nu*((kappa-2*nu)*D-2*nu*E)
            print('example,viscosity,diffusivity',i+1,nu,kappa,'nonzero count',sum(bool(b) for b in vals))
    horizontal=case(S1.subs({x:z,z:x},simultaneous=True),-P.subs({x:z,z:x},simultaneous=True),s.Rational(1,2),s.Rational(3,5),True)
    verify(horizontal)
    with open('sample.json','w') as f:
        dump(sample,f,indent=2)
        f.write('\n')
    bad=0
    for r in altered(sample):
        try:verify(r)
        except ValueError:bad+=1
        else:raise AssertionError(r)
    try:loads('{"nu":[1,1],"nu":[1,1]}',object_pairs_hook=unique)
    except ValueError:bad+=1
    else:raise AssertionError('duplicate field')
    print('18 comparisons, plus transverse-axis switch; nonzero certified',passed+1,'rejected',bad+1)
