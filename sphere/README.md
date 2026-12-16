# A partial result on higher spherical reflection-zero moments

**Question and scope.** [Kriman, Shlivinski and Hadad, Conjecture 1, Eq. (15)](https://arxiv.org/pdf/2611.20479v1) asks for a lower bound on an odd moment of the reflection zeros of a passive coated conducting sphere. We give a conditional analytic reduction valid at every order, and an exact finite proof for orders **2 through 10** under the explicit channel hypotheses below. We do not have a proof uniform in order. The proof uses the delayed channel, not a bound on each individual zero.

## Channel conventions and partial theorem

Use the paper's $e^{i\omega t}$ convention, $z=\lambda/(2\pi b)$ with $b$ the outer radius, and let $R(z)$ denote the modal reflection coefficient in this rescaled variable. Put $w=-1/z=-\omega b/c$. We work with a fixed integer $n\ge2$ and make the following hypotheses:

1. $S(w)=e^{2iw}R(-1/w)$ is analytic and bounded in modulus by one in the open upper half-plane, with $S(-\bar w)=\overline{S(w)}$.
2. As $w\to0$ in that half-plane, $S(w)=e^{2iw}+O(|w|^{2n+1})$. The estimate here is uniform for sufficiently small $|w|$; a regular analytic expansion suffices.

These are the delayed passivity condition and the low-frequency matching assumed for this formulation. See [Bernland, Gustafsson and Nordebo, report §§4.1 and 4.4](https://lup.lub.lu.se/search/files/6306972/1600503.pdf) for the phase correction with the opposite time convention, and [Kriman et al., Eq. (4) and Appendix C](https://arxiv.org/pdf/2611.20479v1) for the long-wavelength order and sign convention. We do not infer these hypotheses from a real-axis modulus bound alone, or assert that every singular constitutive law satisfies them.

Let $z_i$ be the upper-half-plane zeros of $R$, repeated by multiplicity. Put $a=\sum_i\Im z_i$. **For $2\le n\le10$,**

$$
\sum_i \Im(z_i^{2n+1})\ge
-\frac{a^{2n+1}}{[(2n-1)!!]^2}\ge
-\frac{1}{[(2n-1)!!]^2}.
$$

The sums of the imaginary parts converge absolutely. The proof below is for any scalar channel obeying 1–2, so it does not depend on which polarization realizes it. A failure of a proposed proof for abstract channels would not alone produce a coated sphere violating the conjecture.

## 1. What the removed zeros leave behind

The zeros of $S$ are $-1/z_i$. For any finite selection of these, divide $S$ by the corresponding factors

$$
B_i(w)=\frac{1+w z_i}{1+w\bar z_i}.
$$

Each maps the upper half-plane into the disk and has modulus one on the real axis. The quotient stays Schur by the Schwarz lemma after mapping each zero to the disk origin. At $w=iy$ the quotient is $1-2y(1-\sum\Im z_i)+O(y^2)$ for a fixed finite selection, hence $a\le1$. If $a=0$ there are no zeros and we are done.

Hypothesis 2 bounds all $|z_i|$ by a common finite $M$, since $S$ has no zeros close to zero. The product $B=\prod_i B_i$ converges locally uniformly in the upper half-plane and near $w=0$: use $B_i-1=2iw\Im z_i/(1+w\bar z_i)$ and the bound on $a$. On compact sets in the open half-plane the denominators are bounded away from zero by compactness of the allowed $\bar z_i$ in the closed lower half disk. Near zero choose $|w|M<1/2$. The product has exactly the prescribed zeros. The quotient $S/B$ is zero-free and Schur by passage from finite products, with removable values at the zeros. Moreover $|\Im(z_i^r)|\le r M^{r-1}\Im z_i$ by factoring $z_i^r-\bar z_i^r$.

Choose logarithms tending to zero at zero. In a neighborhood of zero

$$
\beta(w)=\frac{\log B(w)}{2i}=\sum_{j\ge0}b_j w^{2j+1},
\qquad b_j=\frac{\sum_i\Im(z_i^{2j+1})}{2j+1},\qquad b_0=a.
$$

Here the even powers vanish by symmetry of the multiset under $z\mapsto-\bar z$. We use the logarithm of $B$ only locally. In contrast $h=\log(S/B)/(2i)$ extends to the entire upper half-plane and has nonnegative imaginary part. It satisfies

$$
h(w)=(1-a)w+\sum_{j=1}^{n-1}h_j w^{2j+1}+O(|w|^{2n+1}),\qquad h_j=-b_j.
$$

By the Herglotz representation, for $y>0$,

$$
\Im h(iy)/y=d+\int_{\mathbb R}\frac{d\mu(r)}{r^2+y^2},
\quad d\ge0,\quad \mu\ge0,\quad \int(1+r^2)^{-1}d\mu(r)<\infty .
$$

At $y\downarrow0$ this gives $1-a=d+\int r^{-2}d\mu$ by monotone convergence, excluding mass at zero. Successively subtracting the terms of orders below $2j$ and dividing by $(-y^2)^j$ leaves $\int r^{-2j}(r^2+y^2)^{-1}d\mu$. Again taking the limit yields $h_j=\int r^{-2j-2}d\mu$ for $1\le j<n$. In particular these coefficients are either all zero or all positive and log-convex by Cauchy–Schwarz. No moment of index $n$ is assumed for this measure.

## 2. A kernel inequality with the sharp constant

Normalize by $a>0$:

$$
\beta(w/a)=w-\sum_{j=1}^{n-1}x_j w^{2j+1}+q w^{2n+1}+O(w^{2n+3}),
\quad x_j=h_j/a^{2j+1},\quad q=b_n/a^{2n+1}.
$$

The $x_j$ retain log-convexity. The function $g(w)=i(1-B(w/a))/(1+B(w/a))$ is Herglotz since $B$ is Schur and nonconstant. Locally $g=\tan(\beta(w/a))$, real and odd. The coefficient matrix through indices $0,\ldots,n$ of

$$
K_g(u,v)=\frac{g(u)-g(v)}{u-v}
$$

is positive semidefinite. Indeed its $(i,j)$ entry is the coefficient of $w^{i+j+1}$ in $g$. As above the odd Taylor coefficients are inverse even moments of a positive measure with a possible nonnegative extra linear term. After separating even and odd indices each block is a Gram matrix of powers of $1/r$; entries between blocks vanish.

Let $\psi$ be the local compositional inverse of $w-\sum_{j=1}^{n-1}x_jw^{2j+1}$ at zero. It is a real odd series beginning with $u$. The matrix of $K_g(\psi(u),\psi(v))$ through the same indices is still positive semidefinite, by triangular congruence. No global mapping property of $\psi$ is used. Write $K=K_{\tan}$ and

$$
A(u,v)=\sum_{j=1}^{n-1}x_j\sum_{r=0}^{2j}\psi(u)^r\psi(v)^{2j-r}.
$$

Then $(u-v)/(\psi(u)-\psi(v))=1-A$ exactly. Also $g(\psi(u))=\tan u+q u^{2n+1}+O(u^{2n+3})$. Through total degree $2n$ this gives

$$
K_g(\psi(u),\psi(v)) = K(u,v)(1-A(u,v))
   +q\sum_{r=0}^{2n}u^r v^{2n-r}.
$$

The last term follows because $A$ has no constant term. For any real polynomial $P$ of degree at most $n$ with $P(0)=1$, extract $[u^nv^n]$ after multiplication by $P(u)P(v)$. This is a nonnegative quadratic form on the reversed coefficient vector. The term multiplying $q$ contributes exactly one.

Use the polynomial $D_n(z)=\sum_{j=0}^n\binom{n}{j}(2n-j)!z^j/(2n)!$ and write $D_n(2iu)=P_n(u)+iQ_n(u)$ with real polynomials. We have

$$
P_n(u)\tan u-Q_n(u)=L_n u^{2n+1}+O(u^{2n+3}),\qquad
L_n=\frac1{(2n+1)[(2n-1)!!]^2}.
$$

To see this, $e^z D_n(-z)$ agrees with $D_n(z)$ through degree $2n$: for degree $j$ factor out $(2n-j)!/(2n)!$ and take $[t^{2n-j}]$ of $\sum_k(-1)^k\binom nk(1+t)^{2n-k}=t^n(1+t)^n$. At degree $2n+1$ the coefficient is $\int_0^1 t^n(t-1)^n\,dt/(2n)!$. Substitute $z=2iu$ in the difference and divide by $2i e^{iu}\cos u$, using oddness. Thus $[u^n v^j]P_n(u)K(u,v)$ vanishes for $0\le j<n$ and equals $L_n$ at $j=n$, by the coefficients of degrees $n+1$ through $2n+1$ in $P_n\tan$.

Combining the identities yields

$$
q\ge -L_n+F_n,\qquad
F_n=[u^nv^n]P_n(u)P_n(v)K(u,v)A(u,v).
$$

**Up to here the argument is independent of the order.** Nonnegativity of $F_n$ is sufficient, not necessary, for the proposed result. In particular for order two, $F_2=x_1/3$. When the original order is at least three the same calculation on its shorter jet gives $-x_2\ge -1/45+x_1/3$, so $0\le x_1\le1/15$.

## 3. An exact certificate for the finite range

If all $x_j$ vanish, $F_n=0$. Otherwise, for $n\ge3$, let $t=x_1>0$ and set $v_1=x_2/x_1$ and $v_i=x_{i+1}/x_i-x_i/x_{i-1}$ for $2\le i\le n-2$. These are nonnegative by log-convexity, and

$$
x_j=t\prod_{r=1}^{j-1}(v_1+\cdots+v_r).
$$

Expand $F_n/t$ and collect the coefficients of the monomials in the $v_i$ as polynomials in $t$. For example,

$$
F_3=x_1^3-2x_1^2/15+2x_1x_2+2x_1/75+x_2/5 .
$$

[verify.py](verify.py) computes these polynomials with rational arithmetic. It builds the coefficients of $\psi$ recursively from $\psi=u+\sum x_j\psi^{2j+1}$, and those of the tangent from its differential equation. For $3\le n\le10$ it certifies positivity of each nonzero coefficient polynomial on $0<t\le1/15$ except for the following monomials, which are handled in groups:

- $v_1^2$ at orders 8, 9 and 10;
- additionally $v_1^4$ and $v_1^3v_2$ at order 10.

For each listed monomial $M$ use the terms with monomials $M/v_1,M,Mv_1$. Here division is formal removal of one factor, so $v_1=0$ is allowed. If a neighbor is shared between two groups ($v_1^3$ at order 10), allocate half its coefficient to each. Denote the resulting coefficients by $A_0,A_1,A_2$. The same positivity test verifies $4A_0A_2-A_1^2>0$, so the group is a nonnegative monomial times a positive quadratic in $v_1$. No term is spent twice.

The test accepts nonzero polynomials with nonnegative power coefficients directly. Otherwise remove any common power of $t$ and express $\sum_{i=0}^d c_i t^i$ in the degree-$d$ Bernstein basis in $s=15t$. Its coefficients are $\sum_{i\le j}c_i\binom ji/(15^i\binom di)$ for $0\le j\le d$. Positive coefficients suffice because the basis is nonnegative and sums to one. Where necessary, midpoint subdivision by repeated averaging gives the coefficients on both halves. The program requires a finite certificate on every subinterval; it never infers a sign from sampling.

Thus $F_n\ge0$ for the stated orders, and multiplying $q\ge-L_n$ by $(2n+1)a^{2n+1}$ proves the partial theorem. The equal-split grouping tested at order 11 did not certify the group centered at $v_1^4$. This is a limit of that certificate, not evidence against the inequality.

## 4. Reproduction, independent checks and scope

Run with assertions enabled in this directory (Python 3.12.3; only the second script needs SymPy 1.14.0):

~~~sh
python3 -B verify.py
python3 -B independent.py
python3 -B controls.py
~~~

[Independent calculation](independent.py). At each order we check the polynomial computed above against the original quadratic form, evaluating $g$ directly from $g'=(\beta(w/a))'(1+g^2)$ as a truncated series and obtaining the powers of $\psi$ by Lagrange inversion:

$$
[u^d]\psi^k=\frac{k}{d}[w^{d-k}]\left(1-\sum_{j=1}^{n-1}x_jw^{2j}\right)^{-d},\qquad d,k>0 .
$$

Both expressions for the form have weighted degree at most $n$ in $x_j$ of weight $j$ and $q$ of weight $n$: a unit of weight costs at least two powers above the leading term in each series. In particular they are affine in $q$. Test $q=0,-7/11$ at every nonnegative integer vector $\alpha$ with $\sum j\alpha_j\le n$ (411 vectors across the nine orders). This determines the polynomials: the products $\prod_j\binom{x_j}{\alpha_j}$ form a basis on the downward-closed index set and give a triangular evaluation matrix with unit diagonal. The nodes need not be physically realizable. We also compare the regrouping to a substitution in a separate polynomial ring over the rationals and check signs by exact real-root counts for mixed-sign polynomials after stripping powers of $t$.

[Controls](controls.py). At a bare conducting surface of radius $b$ the TE reflection is minus the ratio of the incoming to the outgoing Riccati–Hankel function. The incoming function at $1/z$ has polynomial factor $p(iz)$, where

$$
p(s)=\sum_{j=0}^n\frac{(n+j)!}{j!(n-j)!2^j}s^j .
$$

The outgoing one has factor $p(-iz)$. For orders 1 through 10 the leading Hurwitz minors certify all roots of $p$ in the open left half-plane, hence all numerator roots in the upper $z$ half-plane with no cancellation. Newton sums give $a=1$, vanishing intermediate odd moments and equality at the target moment. This is a limiting geometry: a vacuum layer with conducting radius $\rho b$, $0<\rho<1$, simply scales the zeros by $\rho$.

Conversely the pair $(\pm1+i)/2$ has first moment 1 but fifth moment $-1/4<-1/9$. Its third moment is $1/2>0$, contrary to §1 for $n\ge2$. This rules out a first-moment-only argument, not the conjecture.

These are proposed partial results for review. No general solution was found in our 16 December 2026 checks of the Commons data and issue bodies, arXiv, OpenAlex, DataCite and public GitHub. Indexing may be incomplete. The result does not establish the sum rule for singular material models.

The original conjecture is by Kriman, Shlivinski and Hadad. Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), Commons proposers, 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, formulation, derivations, code and writing. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
