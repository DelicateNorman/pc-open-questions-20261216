"""Compare coefficients on a symbolic slice independently of the random minor.
Python 3.12, SymPy 1.14.0 and python-flint 0.9.0.
"""
from itertools import product
from sympy import Matrix, Poly, symbols
from flint import fmpz_mat
from verify import rows


def symbolic():
    # Match six labelled slots, then independently choose the plane or normal dot.
    def match(slots):
        if not slots:
            yield ()
            return
        for j in range(1,len(slots)):
            for remaining in match(slots[1:j]+slots[j+1:]):
                yield ((slots[0],slots[j]),)+remaining
    r,s,t,h,b0,b1,b2,b3 = symbols("r s t h b0 b1 b2 b3")
    p = Matrix((r,s,1,0,0))
    a = Matrix((1,0,t,h,0))
    b = Matrix((b0,b1,b2,b3,0))
    vectors = [p,a,b]
    patterns = set()
    for pairs in match([0,0,1,1,1,2]):
        for mask in product((0,1),repeat=3):
            patterns.add(tuple(sorted((u,v,k) for (u,v),k in zip(pairs,mask))))
    assert len(patterns)==22
    columns = []
    for pattern in sorted(patterns):
        H = 1
        for i,j,k in pattern:
            span = range(2,5) if k else range(2)
            H *= sum(vectors[i][d]*vectors[j][d] for d in span)
        ids = (H.subs({b0:1,b1:0,b2:t,b3:h}),
               H.subs(h,0),H.diff(h).subs(h,0))
        columns.append({(index,key):int(val) for index,f in enumerate(ids)
                        for key,val in Poly(f,r,s,t,h,b0,b1,b2,b3).terms() if val})
    keys = sorted(set().union(*columns))
    mat = fmpz_mat([[d.get(k,0) for d in columns] for k in keys])
    print('symbolic constraints',len(keys),'by',len(columns),'rank',mat.rank())
    assert mat.rank()==22


def planes():
    from sympy import eye
    a,b,c,d = eye(4).columnspace()
    syms = []
    for u,v in ((a,b),(c,d),(a+c,b+d)):
        for z in (u,v,u+v):
            syms.append([int(z[i]*z[j]) for i in range(4) for j in range(i,4)])
    rank = fmpz_mat(syms).rank()
    print('squared vectors in three planes, rank',rank)
    assert rank==9


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    det = fmpz_mat([r for _,r in rows()][:22]).det()
    print('integer minor',det)
    assert det and det%1009==406
    symbolic()
    planes()
