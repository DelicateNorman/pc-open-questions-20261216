# From a residual condition to summable separations

Continue with [the data and recombination](profiles.md). Assume at least two labels. For a finite set of labels the conclusion of this step is automatic. Otherwise enumerate them by positive integers. At each $b$ let
$$
 C_{ij}=2\pi\int F_i F_j,\quad
 C=\sum_{i<j}C_{ij},\quad
 G=\int\sum_i F_i\ln(F/F_i),\quad d(M)=M\ln M-M+1,
$$
with zero summands when $F_i=0$. Pairwise independence at a fixed point and Moyal's identity give
$$
 \mathbb E C_{ij}=2\pi\int f_i(z-t_i b)f_j(z-t_j b)\,d^2 z,
 \qquad \mathbb E\|S-S_0\|_{\rm HS}^2=2\mathbb EC .
$$
Indeed, in the second formula the squared coefficient for the ordered pair $i,j$ is $\|V_i^*D((t_j-t_i)b)V_j\|_{\rm HS}^2=\mathbb E C_{ij}$. Both orders occur. Since $2C\le 2\pi\int F^2=\operatorname{Tr}S^2\le M^2$ and $\|S_0\|\le1$,
$$
 \|S-S_0\|_{\rm HS}^2\ge2C-2M .
$$
For $U=\{M\le R\}$ and $V=U^c$, subtraction on $V$ yields
$$
 \mathbb E[1_U\|S-S_0\|_{\rm HS}^2]\le 2\mathbb E[1_U C]+2\mathbb E[1_V M].
$$

## An infinite-dimensional trace estimate

We cannot simply apply the finite-dimensional trace bound in [2, Eq. (24)]. Write
$$
 M-1=\operatorname{Tr}(T(S-S_0))+X,\qquad
 X=\operatorname{Tr}((I-T)(S-S_0)).
$$
Parseval for the ordered pairs and the displacement isometry imply
$$
 D_T(b):=\mathbb E|X|^2
 =\sum_{i\ne j}|\operatorname{Tr}(V_j(I-T)V_i^*D((t_j-t_i)b))|^2,
 \qquad \int_{\mathbb R^2}D_T(b)\,d^2 b=2\pi\mathcal R_T .
$$
Here the scalar coefficients are bounded by $\|I-T\|\sqrt{w_iw_j}$ by trace Cauchy–Schwarz. Use Tonelli and the two-dimensional change of variables in each term. With $A=4\|T\|_{\rm HS}^2$, the square of a sum bound and HS Cauchy–Schwarz now give
$$
 \mathbb E[1_U(M-1)^2]\le
 A\mathbb E[1_U C]+A\mathbb E[1_V M]+2D_T(b). \tag{2}
$$
The error is integrable by (1); no rank factor is used.

## Absorbing the tail

Set $Z=\sum_i H(F_i)+(1-c_*)M-1$. Its expectation vanishes because $L=c_*$. Since $F/M$ is the Wigner density of a state when $M>0$, we have
$$
 Z\ge G-d(M)\ge G-(M-1)^2,\qquad
 Z\ge\sum_i M_i\ln(1/m_i)-1.
$$
For the first inequality use $H(F)=\sum_iH(F_i)-G\ge c_*M-M\ln M$. The negative part of the entropy integrand of $F$ integrates to at most $M\ln_+(M/\pi)$ and its positive part is bounded in integral by $\sum_i H(F_i)$, so the equality is legitimate. The bound on $d$ follows from $\ln M\le M-1$. For the other estimate use $\pi F_i\le m_i$ and $c_*\le1+\ln\pi$ by the vacuum. Both statements hold at $M=0$ with $d(0)=1$.

Choose $J$ so $\ln(1/m_i)\ge2(A+2)$ beyond $J$, then $R=2J+2$. As the first $J$ masses are each at most one, $Z\ge(A+1)M$ on $V$. Next split $C=C_h+C_t$, with $C_h$ summing pairs among the first $K$ indices. On $U$, for $i>K$, $\pi F_i\le\epsilon_K=\sup_{j>K}m_j$ and $\pi F\le M\le R$. The chord bound on $[0,R]$ for $\ln(1+x/\epsilon_K)$ at $x=\pi(F-F_i)$ gives
$$
 G\ge c_K C_t,\qquad c_K=\frac{\ln(1+R/\epsilon_K)}{2R}\to\infty.
$$
Each tail pair is counted at least once. Taking expectations using (2) gives
$$
 (c_K-A)\mathbb E[1_U C_t]+\mathbb E[1_V M]
 \le A\mathbb E C_h+2D_T(b).
$$
Fix $K$ with $c_K>A$. Writing $\Delta_{ij}=|t_i-t_j|$, we have $\int\mathbb E C_{ij}\,d^2 b=2\pi w_iw_j/\Delta_{ij}^2$. There are only finitely many head pairs. Therefore $\mathbb E[1_U C+1_V M]$ is integrable in $b$. This does **not** assert integrability of $\mathbb E C$ on the plane.

## Packing on the label line

We include the argument from [2, Appendix D] to specify the exponent obtained. Since $C_{ij}\le2M_j$, each
$$
 h_j=\int\mathbb E\left[1_U\sum_{i\ne j}C_{ij}+2\,1_V M_j\right]d^2 b
 \ge 2\pi w_i w_j/\Delta_{ij}^2\quad(i\ne j)
$$
is positive and $\sum_j h_j<\infty$. Reorder by decreasing $h_j$. Then $j h_j\le\sum h_i$, so with $a=\sqrt{2\pi/\sum h_i}$ we have $\Delta_{ij}\ge a\sqrt{w_iw_j\max(i,j)}$.

Fix $i$. In $N\le j<2N$ for dyadic $N$, consider $j\ne i$ with $w_j\le w_i$. Those with $w_j\le w_i/N^2$ contribute at most $1/(a\sqrt N)$ to $\sum w_j/\Delta_{ij}$ by the last display. Group the others into at most $1+2\log_2 N$ dyadic ranges $(d,2d]$. In a group the labels are separated from each other and from $t_i$ by at least $ad\sqrt N$. Ordering by distance on each side of $t_i$ bounds the group's contribution by $4(1+\ln N)/(a\sqrt N)$. These shell bounds are summable uniformly in $i$. Multiply by $w_i$ and sum over $i$; every unordered pair is counted at least once. Thus
$$
 \sum_{i<j} w_i w_j/\Delta_{ij}<\infty . \tag{3}
$$
The [line argument](line.md) completes the proof.
