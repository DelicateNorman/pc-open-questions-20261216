# Small rings II: controlling the two-mode approximation

Use [the uniform energy estimate](spacing.md). For $q\ge12$ and $0\le p<N$, write $\psi=|p\rangle$ and express the wave function unitarily on the unit torus, so integer Fourier index $j$ represents physical momentum $qj$. Let $n_j$ be the occupation numbers, and let
$$
X=\left\langle\sum_j j(j-1)n_j\right\rangle_\psi .
$$
Since the total Fourier index is $p$, the expected kinetic energy is $q^2(p+X)$. All terms of $X$ are nonnegative. We show
$$
X\le 144N/q^4 .
$$

**Contact estimate.** Denote by $T$ restriction to $z_1=z_2$ on the unit torus, in the norm with one copy of Lebesgue measure for the common coordinate. The potential expectation is $(N-1)\|T\psi\|^2$, because the coefficient on each pair in these units is $2c/\Lambda=2/N$. Let $P_i$ project particle $i$ on indices 0 and 1, and $A=P_1P_2$. Then
$$
\|TA\psi\|\le\sqrt2,\qquad
\|T(1-A)\psi\|\le 2\sqrt{2X/N}.
$$
Indeed restriction sums the first two Fourier indices at fixed total index and fixed spectator indices. For $A$ at most two pairs contribute. Split $1-A=(1-P_1)+P_1(1-P_2)$; for the first term use Cauchy–Schwarz with weight $j(j-1)$ on the first index, whose reciprocal sums to 2 on $j\notin\{0,1\}$. Squaring and summing over all totals and spectators gives at most $2X/N$ by symmetry. Use the second index for the other term. The bounds first hold for Fourier polynomials and pass to the form domain by approximation (or the same summation estimates).

By bosonic symmetry the low-pair contact is
$$
(N-1)\|TA\psi\|^2=\frac1N\left\langle l(l-1)+2n_0 n_1\right\rangle,\qquad l=n_0+n_1 .
$$
The equal-index pairs contribute $n_j(n_j-1)$; mixed ordered pairs contribute $4n_0 n_1$ because the two coefficients coincide and add coherently. There are no other terms since totals 0, 1, 2 are orthogonal. For each configuration of total index $p$, let $D=\sum j(j-1)n_j$. Then $N-l\le D/2$, $|p-n_1|\le D$ and $|N-p-n_0|\le D$ by the integer inequalities $|j|,|1-j|\le j(j-1)$ outside the two modes. Thus replacing $(l,n_0,n_1)$ by $(N,N-p,p)$ changes the numerator by at most $5ND$. Including the cross term of the contact by the preceding norm bounds gives
$$
E_p\ge q^2(p+X)+(N-1)+C^0_p-5X-8\sqrt{NX}.
$$
Compare with $W_p\le37N/q^2$. The number $w=q^2\sqrt{X/N}$ satisfies $(1-5/q^2)w^2\le37+8w$, forcing $w<12$ for $q\ge12$. This argument uses the actual Bethe energy, without assuming a variational ordering of eigenstates.

**Density weights.** In this sector the only symmetric two-mode occupation vector is the normalized Fock state $|N-p,p\rangle$. The squared norm outside it is at most $X/2$ since $D\ge2$ there. Up to a phase the distance to the vector is at most $\sqrt X$ (also valid for zero overlap). Hence for adjacent states, using the unitary first-particle shift in [reduction.md](reduction.md), the reverse triangle inequality on magnitudes and [strict positivity](roots.md),
$$
\left|f_{p,1}-\sqrt{(N-p)(p+1)}/N\right|\le 24\sqrt N/q^2 .
$$
The Fock matrix element follows by counting placements of the $p$ ones, equivalently applying $a_1^\dagger a_0/N$ on the two-mode subspace. No Fock phase matching is assumed.

For higher modes use $d_j$ of [reduction.md](reduction.md): $\sum j(j-1)d_j^2\le144/q^4$ and therefore $\sum_{j\notin\{0,1\}} d_j\le 12\sqrt2/q^2=:h$. Since $\sum_{j=0,1}d_j\le\sqrt2$, the total absolute weight from both signs with $|m|\ge2$, even before summing phases, satisfies
$$
\frac2N\sum_{m=2}^{N-1}\sum_{p=0}^{N-m-1}|f_{p,m}|\le 2h(\sqrt2+h).
$$
Indeed at least one index of each such pair is outside the two modes. This last bound is uniform in $N$; the single-mode comparison above needs $\sqrt N/q^2$ small.
