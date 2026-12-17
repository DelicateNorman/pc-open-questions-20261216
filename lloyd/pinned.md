# Pinned field: normalization and a Laplace transform estimate

Use [the statement](statement.md). Write $w_{ij}=r W_{ij}$ for $i\ne j$,
$w_{ii}=0$. In this note we also allow a general positive pin vector $\alpha$
in the stated density. All inverses of the positive definite matrices here
with off-diagonals $-w_{ij}$ are entrywise nonnegative: expand in powers of
$I-M/c$ for $c$ at least the largest eigenvalue. This works also for principal
submatrices, without an irreducibility condition.

## Elimination

Delete row and column $i$, calling the remaining matrix $B$, the edge
column $w$, and the remaining pins $\gamma$. Use the Schur pivot
$D=d_i-w^T B^{-1}w>0$. Then
$$
 \det M=D\det B,\quad
 \alpha^T M^{-1}\alpha=\gamma^T B^{-1}\gamma+k^2/D,\quad
 k=\alpha_i+w^T B^{-1}\gamma .
$$
Substitution in the density gives the same law on $B$ with pins
$\gamma+w$, times
$$
 (2\pi D)^{-1/2} \exp(-(D-k)^2/(2D))\,dD .
$$
Indeed the extra linear term $-w^T B^{-1}\gamma$ from completing the
square combines with $-w^T B^{-1}w/2$. The substitution
$z=(D-k)/\sqrt D$ gives the standard normal density times
$1+z/\sqrt{z^2+4k}$; the odd term integrates to zero.
So the law is normalized by induction (empty matrix has mass one).
Also $k/D$ has mean one conditionally: multiplying the last normal weight
by $k/D$ just reverses the sign in front of the odd term. This proves
$\mathbb E_\alpha(M^{-1}\alpha)_i=1$.

Write $G=M^{-1}$. For $i\ne j$, conditioning on $B$ gives
$$
 \mathbb E_\alpha[G_{ij}\mid B]=(w^T B^{-1})_j/k.
$$
The block inverse gives $B^{-1}\le G_{\hat i,\hat i}$ entrywise,
and every expected entry of $G$ is at most $1/\min_i\alpha_i$ by
the preceding mean identity. Thus
$$
 \mathbb E_\alpha G_{ij}\le
 \frac{\sum_{\ell\ne i}w_{i\ell}}{(\min_\ell\alpha_\ell)^2}.
$$

## Changing the pins

Return to the constant pin $\alpha=h\mathbf1$, $h=2rt b_t$.
For $s>0$ let $\alpha'_j=\sqrt{h^2+2h s t q_j(t)}$. Comparing the two
normalized densities gives exactly
$$
 L(s)=\mathbb E_\alpha e^{-st q(t)\cdot\psi}
 =e^{-\sum_j(\alpha'_j-h)}
 \mathbb E_{\alpha'}\exp\left[-\tfrac12
 \sum_{i<j}(\alpha'_i-\alpha'_j)^2 G_{ij}\right].
$$
The diagonal terms coincide; the off-diagonal correction is the difference
between $(\alpha_i'^2+\alpha_j'^2)/2$ and $\alpha_i'\alpha_j'$ per pair.
Since $0\le\alpha'_j-h\le st q_j(t)$, the last expectation differs from
one by at most
$$
 C t^2 s^2\,\omega(t,H),\qquad
 \omega(t,H)=\max_i\sum_{j\ne i}|(R_t)_{ij}|^2 .
$$
Here $C$ may depend on the graph, $r$ and the compact set of $H$ in
[the Anderson expansion](anderson.md), using the off-diagonal estimate
with $\min\alpha'\ge h$ and $b_t$ bounded below. In particular $\omega$
is bounded, continuous and vanishes at $H=0$.

## Expansion

Write $\sum_j(\alpha'_j-h)=t D(t,s)$ with
$$
 D(t,s)=s\sum_j q_j(t)\chi\left(\frac{s q_j(t)}{r b_t}\right).
$$
It lies between zero and $s$ and has two bounded $t$ derivatives up to
a polynomial in $s$, uniformly on the compact set: $\chi$ and its first
two derivatives are bounded on the positive half-line including zero.
Use the ordinary fractional-power integral
$$
 S_r=1+\frac{p}{\Gamma(1-p)}\int_0^\infty e^{-s}
 (1-L(s))s^{-p-1}\,ds .
$$
Expanding $1-\exp(-tD)$ gives $tD(0,s)$ and
$t^2(\partial_t D(0,s)-D(0,s)^2/2)$ with an $O(t^3)$ remainder bounded
after division by $t^3$ by a polynomial in $s$ vanishing at zero.
This follows by expanding the exponential on the nonpositive axis
then $D$ at zero. Every resulting bound is integrable with this weight.
Consequently
$$
 S_r=1+t p\sum_{u_j>0} b u_j B_r(u_j)
 +t^2 C_r(H)+O(t^3+t^2\omega(t,H)),\qquad
 B_r(u)=\mathbb E \chi(u T/r).
$$
Here $b,u_j$ are as in the Anderson note. $C_r$ is the integral of the
displayed quadratic coefficient with the same prefactor and weight, hence
continuous. It need not be the entire quadratic coefficient away from zero.
The estimate gives the needed $o(t^2)$ error along $(t,H)\to(0,0)$.

For later use, with **uniform weights** $q_j=1/n$ the last expectation in
the transform is exactly one. Thus $\overline\psi=\sum_j\psi_j/n$
has the scalar law of $k/D$ from above with $k=nh$, by equality of
Laplace transforms. This is an assertion about the average, not independence.
