# The angular estimate

Work in the [rotated frame](reduction.md) with any fixed bond angles. Below $\mathbb E$ averages the independent uniform angles $\phi$. For a deterministic unit vector $a$ put $m=a\cdot T$. Perturb the Hamiltonian by $-tNm$ and write $F_t=\beta^{-1}\ln Z_t$, the **total** log partition function divided by $\beta$. Use $\langle\cdot\rangle_t$ for thermal expectation at this perturbation. Then $F'_t=N\langle m\rangle_t$.

## Integration by parts on the circle

Set $X_i=a\cdot r_i$ and $Y_i=a\cdot\tau_i$. Since $\partial_{\phi_i}Y_i=-X_i$,
$$
 \mathbb E[X_i F_t]=\mathbb E[Y_i\partial_{\phi_i}F_t]
 =h\,\mathbb E\langle a\cdot P_i s_i\rangle_t
 +t\,\mathbb E\left[Y_i\langle a\cdot(\partial_{\phi_i}P_i)s_i\rangle_t\right].
$$
The derivative of $P_i$ has operator norm one: in the orthonormal frame $r_i,\tau_i$ it exchanges the two basis vectors with minus signs. Differentiation is valid for finite volume and positive finite $\beta$ by boundedness of the spins. Therefore
$$
 h|\mathbb E\langle m\rangle_t|\le |b_t|+|t|,\qquad
 b_t=N^{-1}\sum_i\mathbb E[X_i F_t]. \tag{1}
$$
This recovers the transverse observable; the parallel component is missing.

## Local flip cost

For a cube $C$ of side $\ell$ with $4\ell\le L$ let
$$
 f_C(\phi_C)=\mathbb E[F_t\mid\phi_C],\qquad
 G_C=\tfrac12(f_C(\phi_C)-f_C(\phi_C+\pi)).
$$
Here and below the shift is simultaneous at all sites of the cube. The spin twist of [1, Appendix A.2] and [3] gives
$$
 \|G_C\|_\infty\le D_d\,\ell^{d-2},\qquad
 D_d=3^d(2d\pi^2+4)/4,\qquad |t|\ell^2\le1 . \tag{2}
$$
For detail let $\gamma_i=\pi(1-\operatorname{dist}_\infty(i,C)/\ell)_+$ with periodic distance. Rotate both spins and field directions by $+\gamma_i$ or both by $-\gamma_i$. The field term stays fixed and the sum of changes of the two bond energies for a bond is at most $(\gamma_i-\gamma_j)^2\le\pi^2/\ell^2$. At most $2d(3\ell)^d$ bonds touch the support. Each transformed $P_i s_i$ rotates as a vector, so the sum of changes of the perturbations costs at most $4|t|(3\ell)^d$. Writing $J=3^d(2d\pi^2\ell^{d-2}+4|t|\ell^d)$, the sum of the two transformed Hamiltonians is at most twice the original plus $J$.

After integrating, Cauchy–Schwarz and invariance of spin measure give $F_t(\phi+\gamma)+F_t(\phi-\gamma)\ge2F_t(\phi)-J$. Conditional averaging off $C$ is invariant under both shifts, and on $C$ they agree modulo $2\pi$. Thus $2f_C(\phi_C+\pi)\ge2f_C(\phi_C)-J$; apply also at the flipped input to prove (2).

Since $X_i$ changes sign on flipping $C$ when $i\in C$,
$$
 \sum_{i\in C}\mathbb E[X_i F_t]=\mathbb E\left[G_C\sum_{i\in C} X_i\right].
$$
Independence gives $\|\sum_{i\in C} X_i\|_2^2=|C|/2$. Average the resulting estimates over all translates of the cube, each site counted equally. Thus $|b_t|\le D_d\,\ell^{d/2-2}/\sqrt2$. In $d=4$ use the stronger [multiscale estimate](four.md) instead.

## Thermal second moment

Let $u>0$, and bound $|b_t|\le B$ for $|t|\le u$. Integration of (1) gives
$$
 \mathbb E(F_{\pm u}-F_0)\le Nu(B+u/2)/h.
$$
Moreover $\operatorname{Var}(F_{\pm u})\le4N(h+u)^2$ by bounded differences: resampling one angle changes the Hamiltonian and hence $F_{\pm u}$ by at most $2(h+u)$, so this follows by the martingale variance decomposition. Jensen applied at each fixed field realization gives
$$
 \beta Nu\langle |m|\rangle_0
 \le \ln\langle e^{\beta Nu|m|}\rangle_0
 \le\ln2+\beta(\max(F_u,F_{-u})-F_0).
$$
The expectation of the maximum exceeds the larger expectation by at most $4\sqrt N(h+u)$, by bounding each absolute fluctuation by its standard deviation in expectation. Summing over the two coordinate vectors and using $m^2\le |m|$ yields
$$
 \mathbb E\langle|T|^2\rangle_0\le 2\left[\frac{\ln2}{\beta Nu}+
 \frac{B+u/2}{h}+\frac{4(h+u)}{u\sqrt N}\right]. \tag{3}
$$
The subscript 0 removes **only the probe**, not the fixed field of magnitude $h$.

For $d<4$ choose $u=L^{-2d/(8-d)}$ and $\ell=\lfloor u^{-1/2}\rfloor$, so $4\ell\le L$ for large $L$. Then $\ell^{d/2-2}$ and $(u\sqrt N)^{-1}$ are both of order $L^{-d(4-d)/(2(8-d))}$. In $d=4$ take $u=L^{-1}$ and $B=O(1/\sqrt{\ln\ln L})$ as proved in [four.md](four.md). This establishes the stated transverse rates.
