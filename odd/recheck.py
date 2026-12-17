"""Re-evaluate both endpoints with exact radical comparisons, plus mutations."""
from fractions import Fraction as F
from pathlib import Path
from itertools import accumulate
import faces  # Only the original validator is used for mutation trials.


def require(b, msg):
    if not b:
        raise ValueError(msg)


# Metric increments below the affine seam (in thousandths).
tab=[0]+list(accumulate([1000,569,473,420,385,358,338,321,307,296,285,277,268,262,
                         255,249,244,238,234,230,226,222,219,215,211,210,206,204,
                         201,199,196,195]))


def metric(j):
    return tab[j] if j<33 else 290*j+234


def verify(a,p,rows):
    # s=a/1000, f=p/100, m=M/10000. X lattice spacing 1/5000000.
    X=5000000
    D=10**7
    scale=10**10
    L=4098*a
    tail=256
    count=0
    for i,(m,A,B) in enumerate(rows):
        require(X>0 and m>=-1 and (m==-1)==(i+1==len(rows)), "path")
        if m==0:
            require(X==5000000 and A==B==0, "kinetic")
            continue
        require(A>0 and B>0, "parameters")
        r,M=(0,10000) if m<0 else (1,m)
        Y=500+i
        top=Y+r
        require(500*D*D>L*L*top, "heat")
        # It suffices to check the affine-tail polynomial at 256 and 257:
        # separately bound the decreasing force square at 256. The quadratic
        # part must be decreasing, tested here before rounding any radical.
        diff=257*metric(257)-256*metric(256)
        gap=r*scale*D+M*diff*scale-B*290*(D//1000)
        require(gap>=0 and 500*(gap*D)**2>=top*(M*diff*scale*L)**2, "tail")
        for x,y in [(X,Y),(X-m if r else 0,top)]:
            cost=F(B*y,500*scale)-F(p*p*scale,40000*A)
            require(cost>0, "zero energy")
            if not x:
                continue
            # Compare each shell directly after multiplying by scale D^2 j^2.
            cap=cost*(5000000*scale*D*D)/x
            num,den=cap.numerator,cap.denominator
            for j in range(1,tail+1):
                h=metric(j)
                n=r*D+M*h
                z=A*n*n+B*h*(D*D//1000)*j*j-j**3*n*scale*D
                gap=num*j*j-den*z
                coeff=den*j**3*M*h*scale*L
                require(gap>0 and 500*gap**2>top*coeff**2, "endpoint")
                count+=1
        if r:
            X-=m
    return count

def controls(header,rows):
    first=next(i for i,s in enumerate(rows) if s[0]>0)
    m,a,b=rows[first]
    bad=[("short", rows[:-1]),("steep",rows[:first]+[(m+100000,a,b)]+rows[first+1:]),
         ("dual",rows[:first]+[(m,a,1)]+rows[first+1:]),
         ("force",rows[:first]+[(m,10**14,b)]+rows[first+1:]),
         ("end",rows[:-1]+[(-1,1,1)])]
    for tag,test in bad:
        for fn in (lambda: verify(*header,test),lambda: faces.check(header,test)):
            try:
                fn()
            except ValueError:
                continue
            raise ArithmeticError(tag+" accepted")


if __name__=="__main__":
    lines=Path(__file__).with_name("faces.txt").read_text().splitlines()
    cases=[]
    for line in lines:
        if line.startswith("row "):
            cases.append((tuple(map(int,line.split()[1:])), []))
        else:
            cases[-1][1].append(tuple(map(int,line.split())))
    for (a,p),rows in cases:
        print(a,p,"endpoint-shell comparisons",verify(a,p,rows),flush=True)
    controls(*cases[0])
    print("both checks reject 5 bad plans")
    old=[419650,425500,434000,442000,458500,478500,489500]
    f=[419650,382950,347200,309400,229250,119625,48950]
    require(len(cases)==7, "row count")
    for ((a,p),_),ox,oy in zip(cases,old,f):
        require(a*208013>1000*ox and a*p*208013>100000*oy, "comparison")
    print("all 7 old rectangles strictly enlarged in both coordinates")
