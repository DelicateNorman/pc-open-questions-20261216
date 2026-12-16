"""Flat-front leading Euler symbol. x = exp(2 pi i/3), x^2=-1-x."""
from sympy import Matrix
def add(x,y):
    return (x[0]+y[0],x[1]+y[1])
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c-b*d
def parts(w,r,j=2):
    if w==0:
        yield ()
    else:
        for i in range(j,min(w,r)+1):
            for t in parts(w-i,r,i):
                yield (i,)+t
def evaluate(r,w):
    cols=list(parts(w,r))
    mat=[]
    for k in range(r//2):
        vals=[(0,1)]*k+[(1,0)]*(r-1-k)+[(k+1-r,-k)]
        el=[(1,0)]
        for x in vals:
            el.append((0,0))
            for i in reversed(range(1,len(el))):
                el[i]=add(el[i],mul(x,el[i-1]))
        row=[]
        for c in cols:
            v=(1,0)
            for j in c:
                v=mul(v,el[j])
            row.append(v)
        mat.extend(zip(*row))
    return cols,Matrix(mat)

if __name__=='__main__':
    for m in range(1,7):
        for r in range(2,2*m+1,2):
            cols,A=evaluate(r,2*m-r)
            rank=A.rank()
            print(m,r,len(cols),rank)
            assert rank==len(cols)-int((m,r)==(6,4))
