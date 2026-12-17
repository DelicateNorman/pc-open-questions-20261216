# Checking the numerical threshold

For $S$ and $b_j$ of [the radial estimate](radial.md), let $S_N$ be the sum through $j=N$. Write
$$
 R(n)=\frac{(4n+1)(4n+5)}{64(n+1)^2},\quad
 U(n)=R(n)+\frac{1}{50(n+1)^4},\quad
 \rho(n)=\left(\frac{2n+1}{2n+2}\right)^2.
$$
For $F=R,U$ define $\Delta F(n)=F(n)-\rho(n)(F(n+1)+1/(4n+5))$. Then
$$
 \Delta R(n)=\frac{-81}{256(n+1)^2(n+2)^2(4n+5)}<0 ,
$$
whereas $\Delta U$ has positive numerator and denominator coefficients after simplification (verified by [algebra.py](algebra.py)). Multiply by $b_n^2$, use $b_{n+1}^2=b_n^2\rho(n)$, and telescope from $N$ to infinity. The endpoint vanishes by $b_n^2\le1/(3n+1)$. Hence
$$
 S_N+b_N^2 R(N)< S < S_N+b_N^2 U(N).
$$
[verify.py](verify.py) uses rational arithmetic. For $N=160$ it gives
$$
 1.094219807613<S<1.094219807614,\qquad
 6.565318845679<6S<6.565318845680 .
$$
For the annuli in the radial proof, $P<4TS$ and $M>2f(T-2)$ at $f>0$. In particular $a/b=3,\ f=7,\ T=40$ gives $M>3P$. This is a failure of a sign test on arbitrary dominated pairs only.

## Independent evaluation

For a unit vector $e$ consider $\int_{\mathbb R^2}|x|^{-3/2}|x-e|^{-1}\,dx$. Integrate in polar coordinates and use the angular expansion in the radial proof. The two radial pieces below and above one each contribute $2\pi\sum_j b_j^2/(2j+1/2)=4\pi S$. Alternatively insert the two gamma integrals for powers of squared length, with parameters $3/4,1/2$ and integration variables $s,t>0$. Gaussian integration in $x$ gives the factor $\pi e^{-st/(s+t)}/(s+t)$. With $s=uv$, $t=u(1-v)$, the $u$ integral gives $\Gamma(1/4)[v(1-v)]^{-1/4}$ and the remaining beta integral is $B(1/2,1/4)$. All integrands are nonnegative. Consequently
$$
 8\pi S=\frac{\pi\Gamma(1/4) B(1/2,1/4)}{\Gamma(3/4)\Gamma(1/2)}
 =\pi\frac{\Gamma(1/4)^2}{\Gamma(3/4)^2}.
$$
[algebra.py](algebra.py) uses independent Arb ball arithmetic for this expression.
