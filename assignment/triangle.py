"""Symbolic integral of the three possible tree densities and cell-mass moments."""
import sympy as S

b,c,u=S.symbols("b c u",real=True)


def integrate(F):
    # On b>=c. The other half follows by swapping b,c and B,C.
    return S.integrate(S.integrate(S.expand(F),(c,0,b)),(b,0,1))


def test():
    # Sites A=(0,0), B=(1,0), C=(0,1), sampling square [0,1]^2.
    # b,c are site heights relative to A in dot-product coordinates.
    short=1-b
    weights=[c*b,c*short,b*short]
    by_half=[2*integrate(w) for w in weights]
    center=[2*by_half[0],by_half[1]+by_half[2],by_half[2]+by_half[1]]
    assert center==[S.Rational(1,2),S.Rational(1,4),S.Rational(1,4)]
    A=b*c
    B=S.integrate(c+u-b,(u,b,1))
    C=1-A-B
    J=S.Matrix([B,C]).jacobian([b,c]).det()
    assert S.expand(J-sum(weights))==0
    for i in range(5):
        for j in range(5-i):
            for k in range(5-i-j):
                val=2*integrate(J*A**i*(B**j*C**k+B**k*C**j))
                assert val==2*S.factorial(i)*S.factorial(j)*S.factorial(k)/S.factorial(i+j+k+2)
    print("tree centers A,B,C",center,"mass Jacobian",S.factor(J),"35 Dirichlet moments passed")


if __name__=="__main__":
    test()
