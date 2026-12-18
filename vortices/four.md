# Four vortices: a finite check on the quadrupole

Our [witness](witness.json) proves $\mathbb E|P f|^2<3/125$ for $N=4$. The expectation is over initial data, and the square is **after** time averaging. Here $f=\sum_j z_j^2/4$, $h=(1/i)\dot f$ and $P$ denotes averaging, with the rescaled time in [the general calculation](quadrupole.md). We give the derivation of the [checker](verify.py).

## Coordinates

Write the ordered configuration as
$$
 (x+y+z,\ x-y-z,\ -x+y-z,\ -x-y+z).
$$
The three columns are orthogonal with squared length four. Hence $w=(x,y,z)$ is uniform on the unit sphere in $\mathbb C^3$ and $f=x^2+y^2+z^2$. The pair differences are twice the six forms $x\pm y,x\pm z,y\pm z$, up to signs. Denote this list of forms by $E$. Then
$$
 h=\tfrac12\sum_{\ell\in E}\ell/\bar\ell,\qquad
 D=\prod_{\ell\in E}\ell,\qquad H=D\bar D .
$$
The Vandermonde in [the range criterion](range.md) is a nonzero constant times $D$. In these coordinates the rescaled velocity is $\dot w=(i/4)\overline{\partial\log D}$ by the transpose of the coordinate matrix divided by four. Thus
$$
 Lp=\sum_{j=1}^3\left(\frac{\partial H}{\partial\bar w_j}\frac{\partial p}{\partial w_j}
 -\frac{\partial H}{\partial w_j}\frac{\partial p}{\partial\bar w_j}\right)
 = (4/i)H\dot p.
$$
Since $H$ is conserved, $P Lp=0$ for all polynomials $p$.

## The inputs and the norm

For the integer `b` between 0 and 10, form monomials $w^\alpha\bar w^\beta$ with $|\alpha|=b+2$, $|\beta|=b$ and each $\alpha_j+\beta_j$ even. Use one sum of **distinct** monomials per simultaneous permutation orbit. Sort the orbits by their lexicographically least $(\alpha_1,\alpha_2,\alpha_3,\beta_1,\beta_2,\beta_3)$. Multiply each sum by the corresponding integer in `orbit_coeffs` and add to obtain $p$. Both $p$ and $G=Lp$ are invariant under all signed permutations; $H$ is as well. The checker expands $D$ up to overall sign by the alternating determinant on powers $0,2,4$ and computes $G$ by the displayed bracket. Its bidegree is $(b+7,b+5)$.

Let $a$ be `phase` and $s>0$ be `scale`, both integers. The trial residual is
$$
 r=f-(G+a h)/s,\qquad
 \mathbb E|Pf|^2\le\mathbb E|r|^2
 =\tfrac12-\frac{2a}{s}-\frac{2\langle G,f\rangle}{s}
 +\frac{\|G\|_2^2+2a\langle G,h\rangle+a^2 V_4}{s^2},
$$
where brackets are expectations of the first times the conjugate of the second (real here by conjugation symmetry). [The general calculation](quadrupole.md) gives $\langle f,h\rangle=1$ and $V_4=15/2+18\log(3/4)$. The first 18 terms of $-\sum_{j\ge1}4^{-j}/j$ give an upper bound for the logarithm.

For polynomial terms use
$$
 \mathbb E[w^\alpha\bar w^\beta]
 =\mathbf1_{\alpha=\beta}\frac{2\prod_j\alpha_j!}{(2+|\alpha|)!}.
$$
Each input to `inner` has a single bidegree, so after matching phase differences the denominator is constant. For $\langle G,h\rangle$, symmetry reduces to three times $\mathbb E[G\,\bar U/U]$, $U=(x-y)/\sqrt2$. Substitute $x=(V+U)/\sqrt2,\ y=(V-U)/\sqrt2$. For a monomial $x^A y^B z^C\bar x^D\bar y^E\bar z^F$ we must have $C=F$. In the unbarred expansion select the coefficient of $U^{j+2}V^{D+E-j}$ and in the barred expansion that of $\bar U^j\bar V^{D+E-j}$. The phase quotient leaves matched indices $j+1,D+E-j,C$, so use the same factorial rule and sum over $0\le j\le D+E$. This is `mixed` in [polys.py](polys.py).

For the supplied input the result before bounding the logarithm is exactly
$$
 -\frac{140802029566842973037215621}{329820499008000000000000000}
 +\frac{19407170297449}{10^{14}}\big(15/2+18\log(3/4)\big).
$$
The squared residual lies between $0.023675$ and $0.023676$. This is **not** a lower bound on $\mathbb E|Pf|^2$. We use no optimality assumption about the floating search.

## Independent check by a covariance integral

[gaussian.py](gaussian.py) forms the product from all six edges, divides by each edge or conjugate in turn to reconstruct the vector field, and differentiates with exact polynomial arithmetic. Lift $f$ by $(w\cdot\bar w)^{b+5}$ and set $R=sf_{\rm lifted}-G$, of bidegree $(n,m)=(b+7,b+5)$. For the norm of $R$, sum all complex Gaussian monomial pairings, multiplying by $2/(n+m+2)!$ to restrict to the sphere. For $\mathbb E[R\,\bar U/U]$ the analogous radial factor is $2/(n+1)!$ since $n=m+2$.

With independent standard complex Gaussian coordinates, write
$$
 \bar U/U=\bar U^2\int_0^\infty e^{-t|U|^2}\,dt.
$$
The exchange with expectation is absolutely integrable after multiplying by $R$, as the absolute integral is $\mathbb E|R|$. The tilt contributes normalization $q=(1+t)^{-1}$ and reduces the variance of $U$ to $q$. Contracting the two $\bar U$ factors by Gaussian integration by parts gives $q^2\partial_U^2 R$. Changing variables leaves
$$
 \int_0^1 q\,\mathbb E_q[\partial_U^2 R]\,dq,
 \qquad \partial_U^2=\tfrac12(\partial_x-\partial_y)^2 .
$$
The tilted covariance for $(x,y)$ has diagonal $(1+q)/2$ and off-diagonal $(1-q)/2$. Recursively pairing one Gaussian factor at a time gives a polynomial, integrated term by term. This yields the same two rational coefficients as the first computation. For a separate logarithm enclosure use $\log(3/4)=-2\operatorname{artanh}(1/7)$, truncating at power 21 and bounding the remaining positive series for the magnitude by a geometric tail.
