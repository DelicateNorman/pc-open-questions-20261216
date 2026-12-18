# Sequences with one surviving eigenvalue

Use the [notation and identities here](gap.md). Suppose $G=G_N$ are nonzero fixed points, $N\to\infty$ (subsequences allowed). Let $\eta$ be the second largest **absolute** eigenvalue of $G$ acting on symmetric matrices, counted with multiplicity.

**Claim submitted for review.** If $\eta=o(1)$, then
$$
 \liminf N(1-Q)\ \ge\ 24+\frac{32\sqrt6}{3}.
$$
We do not assume block symmetry or prescribe the rate of spectral decay. As shown in the [construction](blocks.md), equality is achievable in this class.

## 1. Size and spread of the leading mode

Pass to a subsequence realizing a finite liminf, as otherwise there is nothing to prove. Use further subsequences to take limits of bounded scalars below. Since $L\le N$ and $L(1-Q)=\Delta\ge2E\ge2/9$, we have $\Delta=O(1)$, $E=O(1)$ and $L/N$ bounded away from zero. In particular $Q\to1$.

Decompose
$$
 GZ=\lambda A\langle A,Z\rangle+WZ,\quad
 \|A\|_F=1,\quad WA=0,\quad \|W\|_{\rm op}=\eta.
$$
Here the operator norm is for the Frobenius metric. Take $A$ diagonal by a field rotation, entries $d_i$, $s=\max_i |d_i|$, $\mu_N=\operatorname{tr}A/\sqrt N\ge0$. Then
$$
 L/N=\lambda\mu_N^2+O(\eta),\qquad
 \|B\|_F^2/N=\lambda^2\mu_N^2+O(\eta^2).
$$
The difference is $2E/N$, and $|\lambda|\le\sqrt E$. Thus $\lambda\to1$ and along a subsequence $\mu_N\to\mu>0$. With $\kappa=(\lambda-\lambda^2)/2$,
$$
 K(A)=\kappa A,\qquad |\kappa|\operatorname{tr}A
 =|\langle A,R\rangle|\le s E .
$$

The fixed point equation gives $G=J+H$, where
$$
 J_{ijkl}=\lambda^2(A_{ij}A_{kl}+A_{ik}A_{jl}+A_{il}A_{jk})
$$
and $H$ is the sum of the same three pairings of $W^2$. Write a subscript $v$ for contracting the first index against a unit vector $v$. We have
$$
 \|H\|_F\le3\eta\sqrt E,\qquad
 \|H_v\|_F\le3\eta\sqrt{r_v},\qquad
 \|J_v\|_F^2=\lambda^4(3\|Av\|^2+6\|A^2v\|^2).
$$
Indeed each row of $W$ is a row of $G$ projected off $A$ on the right, also after contraction. Multiplication by $W$ costs at most $\eta$ and the three index permutations keep the first index fixed. The last equality follows by expanding the three terms. In particular $\sqrt{r_v}=\|G_v\|_F\le C\|Av\|$ uniformly.

Put $M=\sum_j d_j^3$. For each $i$,
$$
 \kappa d_i=\sum_{jkl} d_j G_{ijkl}^2
 =\lambda^4 d_i^2(d_i+2M+6d_i^3)+O(\eta s d_i^2).
$$
For $J$, the $j=i$ term gives $\lambda^4 d_i^3(1+8d_i^2)$, and the others give $2\lambda^4 d_i^2(M-d_i^3)$. The error follows by the row bounds and Cauchy–Schwarz.

If $|M|\le s/4$, divide by $d_i$ at a maximum of $|d_i|$. Otherwise take an entry of the sign of $M$ with $|d_i|\ge s/4$, possible since $M$ is the average of $d_j$ with weights $d_j^2$. Either choice gives $\kappa\ge c_0 s^2$ for an absolute $c_0>0$ eventually. The trace estimate now gives $s=O(N^{-1/2})$. Since $s\ge1/\sqrt N$, $\kappa$ is bounded above and below by positive constants times $1/N$.

## 2. Two possible nonzero limits

The row bounds give $\|R\|_{\rm op}=O(1/N)$ in the ordinary matrix norm. The map $K$ preserves the positive cone. Applying it to $-I\preceq Z\preceq I$ for any eigenmatrix of ordinary operator norm one bounds the absolute eigenvalue by $\|K(I)\|_{\rm op}=\|R\|_{\rm op}$. Thus $G-G^2=2K$ improves $\eta=o(1)$ to $\eta=O(1/N)$.

Let $U_0=\sqrt N A$, $u_i=\sqrt N d_i$ and $c_N=N^{-1}\sum_i u_i^3$. Pass to limits $c_N\to c$, $N\kappa\to k>0$. Dividing the row identity by $d_i$ and rescaling yields **uniformly** for $u_i\ne0$
$$
 N\kappa=\lambda^4 u_i(u_i+2c_N)+O(N^{-1}).
$$
This includes arbitrarily small nonzero entries before taking the limit. All nonzero $u_i$ therefore approach the two-point set of roots of $u^2+2cu-k=0$, say $a>0$ and $-b<0$. Zero entries are exactly free directions by the row estimates (and $\lambda\ne0$). In particular no nonzero outliers can stay near zero.

## 3. What a condensate costs

Take an active optimizing direction $v$ in the [residual identity](gap.md); $Q>0$ eventually. Write $\ell=\lim\|U_0v\|^2>0$, $t=\lim v^tU_0 v$ after subselection. The row estimates and $\|W I\|_F\le\eta\sqrt N$ give
$$
 N r_v\longrightarrow3\ell,\qquad
 B=\lambda\mu_N U_0+O_F(N^{-1/2}).
$$
Here $O_F$ denotes a Frobenius bound. Since $\Delta\ge4\tau r_v$, $\tau=O(N)$; since $\tau\beta=QL$ is of order $N$, $\beta$ stays away from zero. Hence $\beta\to-\mu t>0$, $\tau/N\to\mu/(-t)$. On both limiting roots $u^2+bu\ge0$, so $\ell\ge b(-t)$.

Contracting $J+H$ with $vv^t$ and using the improved row bound gives
$$
 V=\frac{\lambda^2}{N}\big[(v^t U_0v)U_0+2(U_0 v)(U_0 v)^t\big]+O_F(N^{-3/2}).
$$
In $D=B+\tau V$ the coefficient of $U_0$ tends to zero. As $\|U_0\|_{\rm op}=O(1)$, in **ordinary operator norm** $D$ differs by $o(1)$ from $2(\tau/N)(U_0 v)(U_0 v)^t$. We do not assert this in Frobenius norm. Therefore $\liminf\|D\|_F^2\ge4(\mu\ell/(-t))^2\ge4\mu^2 b^2$. Also $E\to3$ by summing the formula for $\|J_v\|_F^2$ over an orthonormal basis and using $\|H\|_F=o(1)$. Thus
$$
 \liminf\Delta\ge6+12\mu b+4\mu^2 b^2 .
$$

## 4. Moment constraints and minimization

Let $p$ be the limiting active fraction, positive since the bounded entries have mean square one. The limiting roots obey $b-a=2c$. From $u^3=(a-b)u^2+ab u$ on the roots and zero, $c=a-b+ab\mu$. Hence with $r=b/a$, $\mu b=3(r-1)/2$ and $r>1$. Since $u^2\ge a u$ on this same set, $1\ge a\mu$, implying $r\le3$. Averaging $u^2=(a-b)u+ab$ on active entries gives $1=(a-b)\mu+ab p$, so
$$
 \mu^2=p\,\frac{9(r-1)^2}{2(3r^2-4r+3)} .
$$
All these moment substitutions are valid by the uniform two-root conclusion, including when a root has zero limiting frequency.

Since $L/N\to\mu^2$, the lower bound on $\Delta$ gives
$$
 \liminf N(1-Q)\ \ge\
 \frac{2(3r^2-1)(3r^2-4r+3)}{3p(r-1)^2}.
$$
Minimizing as in the [two-block calculation](blocks.md) and using $p\le1$ proves the claim. A strict improvement over the construction would have to keep at least two eigenvalues away from zero on an appropriate subsequence.
