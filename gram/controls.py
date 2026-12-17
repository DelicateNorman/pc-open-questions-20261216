"""Controls for the exact witness reader."""
from itertools import combinations
from copy import deepcopy
import sympy as sp
from candidate import check, output, positive, matrix


def k4():
    G=sp.diag(11,2,2,2,2,2,2,11)
    edges=[[*e,2] for e in combinations(range(4),2)]
    samples=[]
    for p,q in [(1,2),(2,1)]:
        M=[[str(p)+"/3",0],[0,str(q)+"/3"]]
        samples.append([deepcopy([M,M]) for _ in edges])
    return dict(edges=edges,sites=[dict(G=[[int(v) for v in r] for r in G.tolist()],
                      lower="19/10") for _ in range(4)],solutions=samples)


def reject(record,reason):
    try:
        check(record)
    except ValueError as exc:
        if not str(exc).startswith(reason):
            raise
        print("rejected:",exc)
        return
    raise ArithmeticError("accepted false witness")

if __name__=="__main__":
    reject(k4(),"upper Gram bound")
    x=k4()
    x["solutions"][1]=x["solutions"][0]
    reject(x,"assignments coincide")
    x=k4()
    x["sites"][0]["G"][0][0]=9
    reject(x,"not fixed")
    x=k4()
    x["sites"][0]["G"][1][0]=1
    reject(x,"Gram: not Hermitian")
    x=k4()
    x["edges"][0]=x["edges"][1]
    reject(x,"invalid or repeated")
    for first,msg in [("trace",[[1,0],[0,1]]),
                      ("message: nonpositive",[[1,0],[0,0]])]:
        x=k4()
        x["solutions"][0][0][0]=msg
        reject(x,first)

    A=matrix([[1,["1/3","1/3"]],[["1/3","-1/3"],1]],2)
    B=sp.Matrix([[2,sp.I,0],[-sp.I,3,1],[0,1,2]])
    for m in (A,B):positive(m,"test input")
    legs=[2,3,2]
    msgs=[A,B,A.conjugate()]
    w=sp.Matrix([i+sp.I*((i*i+1)%5) for i in range(12)])
    G=sp.eye(12)+w*w.H/1000
    positive(G-sp.eye(12)/2,"control lower")
    positive(5*sp.eye(12)/2-G,"control upper")
    count=0
    for i,d in enumerate(legs):
        y=output(G,legs,msgs,i)
        positive(y,"output")
        for a in range(d):
            for b in range(d):
                factors=msgs.copy()
                Z=sp.zeros(d)
                Z[a,b]=1
                factors[i]=Z
                expected=(G*sp.kronecker_product(*factors)).trace().expand()
                if (expected-y[a,b]).expand()!=0:
                    raise ArithmeticError("transpose convention")
                count+=1
    print("complex matrix unit probes:",count)
