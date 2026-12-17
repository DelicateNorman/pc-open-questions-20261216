# A bound for one connected component

Write $D_r=(3r)!/(3r/2)!$ for the number of gluings of $r$ labelled triangles (even $r$), $M_r(z)$ for their total weight, and $C_r(z)$ for the total restricted to connected gluings. We use $z^F$, not $z^{F-1}$. Connected means that the side pairing connects the triangles. Identifications of corners cannot connect distinct components of that graph.

**Claim.** For every fixed $B>0$, uniformly for $0<z\le B r^{2/3}$,
$$
 C_r(z)\le D_r \exp(O_B(r^{5/6})).
 \tag{1}
$$
For $z\ge1$ we also have $C_r(z)\ge D_r(1-o(1))$.

For the lower bound, a disconnected pairing isolates a subset of even size $2\le s\le r/2$. Its union bound is the sum of
$\binom rs\binom{3r/2}{3s/2}/\binom{3r}{3s}$.
By Stirling with bounded remainder each summand is at most
$K\exp[-r H(s/r)/2]$, with binary entropy $H$ using natural logs, hence at most $K(s/r)^{s/2}$. Split at $\sqrt r$ to get $o(1)$.

## Removing isolated Gaussian pairs

By monotonicity, round up to an integer $d\le (B+1)r^{2/3}$. For a GOE matrix $G$ with diagonal variance 2 and off-diagonal variance 1, Wick expansion gives $M_r(d)=E T^r$, $T=\operatorname{Tr}G^3$: each covariance pairs two sides and sums the two possible endpoint bijections, each free vertex gives a factor $d$. Partitioning the triangles by components shows $C_r(d)=\kappa_r(T)$ by the moment-cumulant formula. Odd sizes give zero. All exponential generating functions involving cubic polynomials below are **formal**.

By orthogonal tridiagonalization (Dumitriu–Edelman Theorem 2.1, scaled by $\sqrt2$), take independent $a_i\sim N(0,2)$ and $b_i\sim\chi_{\nu_i}$ with $\nu_i=d-i$, $1\le i<d$, for the diagonal ($1\le i\le d$) and subdiagonal. Set $\nu_0=\nu_d=0$. Direct multiplication gives
$$
 T=L+R,\quad L=\sum_i h_i a_i,\quad h_i=3(\nu_{i-1}+\nu_i),\quad
 R=\sum_i a_i^3+3\sum_{i<d}(a_i+a_{i+1})(b_i^2-\nu_i).
$$

In a moment expansion of this expression, group the elementary occurrences into cumulant blocks of the independent variables $a_i$ and $b_i^2-\nu_i$. Every contribution is nonnegative: only pairs of equal-index Gaussians survive, with weight 2; centered chi-squares have zero first cumulant and cumulants $\nu_i 2^{j-1}(j-1)!$ at $j\ge2$ by their Laplace transform. A block joins the labelled factors containing its occurrences. Grouping these diagrams by their connected components proves that the connected ones give the cumulant, including all multiplicities. For $r>2$ none of them pairs two $L$ factors: this would isolate those two labels.

Keep **all** diagrams without an $L$-$L$ pair. For $p$ specified $L$ labels, their sum is
$$
 p![t^p] E\!\left[e^{t L-t^2 E L^2/2} R^{r-p}\right]
 =p![t^p] E R(a+2th,b)^{r-p}.
$$
Indeed the subtracted quadratic cancels the exponential generating function of isolated $L$ pairs; the equality is Gaussian translation. The right side before extraction is a polynomial with nonnegative coefficients by the same block argument. At any real $t>0$ this gives
$$
 C_r(d)\le\sum_{p=0}^r\binom rp p!t^{-p}
 \|R(a+2th,b)\|_r^{r-p}.
 \tag{2}
$$
Here $\|\cdot\|_q$ denotes the probability $L^q$ norm. Dropping the connected restriction before removing the pairs would lose the estimate at the scale of interest.

## The shifted residual

Set $t=r^{-1/2}$, $u_i=b_i-\sqrt{\nu_i}$ and
$S^2=\sum a_i^2+2\sum u_i^2$. Then
$$
 \|S^3\|_r \le D_r^{1/r}(1+O_B(r^{-1/6})).
 \tag{3}
$$
Indeed $P(|u_i|>v)\le2e^{-v^2/2}$ by the chi-square Chernoff bound: for $x=b_i/\sqrt{\nu_i}$ the exponent cost is
$\nu_i(x^2-1-2\log x)/2\ge \nu_i(x-1)^2/2$ on either tail. For $\lambda=(1-r^{-1/6})/4$, integrating this tail gives $E e^{2\lambda u_i^2}\le 1+2/(1-4\lambda)$, and $E e^{\lambda a_i^2}=(1-4\lambda)^{-1/2}$. Independence gives $\log E e^{\lambda S^2}=O(d\log r)$. Bound $E S^{3r}$ by this exponential moment times $(3r/(2e\lambda))^{3r/2}$. Now use Stirling,
$D_r^{1/r}=(6r/e)^{3/2}\exp(O(1/r))$, and $d\log r/r=O_B(r^{-1/6})$.

Let $H$ have diagonal $a$ and subdiagonal $u$. The unshifted term with $u_i^2$ replacing $b_i^2-\nu_i$ is $\operatorname{Tr}H^3$, of absolute value at most $S^3$ by the eigenvalue norm inequality. For $w=2th$ we have $\|w\|_\infty=O_B(r^{1/6})$, $|w|_2=O_B(r^{1/2})$ (Euclidean norm). Shifting the trace costs at most a constant times
$\|w\|_\infty(S^2+|w|_2^2)$
by expansion. The remaining term with $2\sqrt{\nu_i}u_i$ costs at most
$K\sqrt d(S+|w|_2)S$
by Cauchy–Schwarz. Thus the two errors together have $L^r$ norm $O_B(r^{4/3})$ by (3) and monotonicity of norms.

Consequently we can use $U=D_r^{1/r}(1+K_B r^{-1/6})$ as an upper bound for the norm in (2) for large $r$. Divide (2) by $U^r$; it is bounded by a geometric sum with ratio $r/(tU)\to(e/6)^{3/2}<1$. This proves (1), increasing the constant for the finitely many small sizes, including $r=2$.
