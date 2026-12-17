"""Check the boundary example directly, using integer transfer powers."""
from itertools import permutations
from math import prod, factorial
from sympy import Matrix, eye

T=Matrix([[2,1,0],[0,2,0],[0,0,1]])


def need(ok):
    if not ok:
        raise ArithmeticError("boundary control failed")


def ray(M,w):
    kernel=(M-w*eye(3)).nullspace()
    need(len(kernel)==1)
    v=kernel[0]/sum(kernel[0])
    need(min(v)>=0)
    return v


def lengths(perm):
    free=set(range(len(perm)))
    while free:
        k=free.pop()
        j=perm[k]
        length=1
        while j!=k:
            free.remove(j)
            length+=1
            j=perm[j]
        yield length


if __name__=="__main__":
    need(T.eigenvals()=={2:2,1:1})
    pairs=[(x,y) for x in (1,2) for y in (1,2)
           if ray(T,x).dot(ray(T.T,y))>0]
    need(pairs==[(1,1)])
    print("pairs with positive overlap:",pairs)
    traces=[(T**k).trace() for k in range(9)]
    for n in range(1,9):
        actual=sum(prod(int(traces[k]) for k in lengths(pi))
                   for pi in permutations(range(n)))
        exp=sum((k+1)*2**k for k in range(n+1))
        need(actual==factorial(n)*exp)
        print(n,exp)
