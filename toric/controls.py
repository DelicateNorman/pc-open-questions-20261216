"""Positive controls, rejection of invalid inputs, and specialization traps."""
import json
from itertools import combinations_with_replacement
from algebra import C, ONE, ZERO, equations, rules, multiply, associative, verify_five
from candidate import cubic_test
from lattice import read_cases, HERE, demand
from residue import test_zero

def reject(fun,*args):
    try:
        fun(*args)
    except ValueError:
        return
    raise AssertionError('unexpected success')

def controls():
    data=read_cases()
    # A deliberately non-toric cubic: x0^3 + 6*z0*x1*x2*x3.
    good=json.loads((HERE/'synthetic.json').read_text())
    demand(cubic_test(json.dumps(good))==1,'intermediate example')
    n,terms,k=good
    for bad in [None, [n,terms,2], [n,terms,True], [n,terms,0],
                [n,terms,3], [n,terms[:1],k], [n,terms*0,k],
                [n,terms+[[1,1,4,[0]*4,2]],k],
                [n,terms+[[0,0,2,[0,-1,0,0],1]],k],
                [n,terms+[[1,1,1,[0]*4,0.5]],k],
                [n,terms+[[1,2,3,[1,0,0,0],-1]],k]]:
        reject(cubic_test,json.dumps(bad))
    # A diagonal cubic at z=0; at generic z, the last three coordinates
    # form a single block. Joining all four removes the intermediate value.
    diagonal=[[i,i,i,[0]*4,1] for i in range(4)]
    def cube(start):
        return [[i,j,k,[1,0,0,0],1]
                for i,j,k in combinations_with_replacement(range(start,4),3)]
    demand(cubic_test(json.dumps([4,diagonal+cube(1),1]))==1,'generic split')
    reject(cubic_test,json.dumps([4,diagonal,1]))
    reject(cubic_test,json.dumps([4,diagonal+cube(0),1]))
    print('Two intermediate cubics; 13 rejected claims or inputs')

    X=data['13b0c3564edc'][1]
    Y=data['011bd46d2179'][1]
    demand(test_zero(Y)==0,'zero control')
    demand(test_zero(X)==5,'positive modular upper bound only')
    reject(test_zero,Y,1000005)
    reject(verify_five,Y,False,0,1)
    reject(verify_five,X,False,0,1)
    q=rules(*equations(X,False,0),4000)
    T=multiply(q)
    demand(associative(T),'unaltered product')
    # Perturb a coefficient by a nonzero polynomial invisible at a=1.
    T[1,1][2]+=C.gen(0)-ONE
    demand(not associative(T),'missed a false polynomial identity')
    print('Both extremes checked; composite modulus, inadequate rows and altered product rejected')

if __name__=='__main__':
    controls()
