"""Structural and algebraic negative controls, plus known true phase examples."""
from candidate import validate
from itertools import product,combinations
from math import prod
base=dict(A=[1,0,1],B=[0,1],K=[[1,0,1]],points=[1,2,3,4])

def reject(want,**kw):
    try: validate(dict(base,**kw))
    except ValueError as exc:
        if str(exc)!=want:raise
        print('expected:',exc)
        return
    raise AssertionError('invalid counterexample accepted')

reject('affine line',A=[1])
reject('reducible curve',A=[0,1,1])
reject('bad univariate',A=[1,False,1])
reject('P must be even and vanish at zero',K=[[0,0,1]])
reject('P must be even and vanish at zero',B=[1],A=[0,1],K=[[0,0,1]])
reject('multiple component',K=[[1,0,1],[0,1,1],[2,1,1]])
reject('repeated monomial',K=[[1,0,1],[1,0,-1]])
reject('pole',A=[0,1],B=[-1],K=[[2,0,1]],points=[0,2,3,4])
reject('three-soliton identity failed',K=[[3,0,1]])
reject('three-soliton identity failed',K=[[1,2,1],[0,1,3]])
for n in range(4,9):
    for K in [[[1,0,1]],[[1,2,1],[0,1,2]],[[1,0,-2],[1,2,3],[0,1,6]]]:
        reject('higher residual is zero',K=K,points=list(range(1,n+1)))

# Excluded example u(v-u^3)^3 passes 3SC but fails 4SC.
# A direct calculation here checks that a nonzero residual can occur near the problem.
def raw(ts):
    def P(x,y):return x*(y-x**3)**3
    def term(e):
        v=[(s*t,s*t**3) for t,s in zip(ts,e)]
        return P(*map(sum,zip(*v)))*prod(e[i]*e[j]*P(v[i][0]-v[j][0],v[i][1]-v[j][1]) for i,j in combinations(range(len(ts)),2))
    return sum(term(e) for e in product([-1,1],repeat=len(ts)))
assert raw([1,2,3])==0 and raw([1,2,3,4])!=0
reject('multiple component',A=[1],B=[0,0,0,-1],K=[[1,2,1],[4,1,-2],[7,0,1]])
print('excluded repeated-factor S4:',raw([1,2,3,4]))
