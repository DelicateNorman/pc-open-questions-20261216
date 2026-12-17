# An exact reduction to compactly supported moment tests

This note concerns the proposed density limit in [Kaneko, Motegi and Sato, §§3–4](https://arxiv.org/pdf/2611.25343v1), not the distinct long-time variance conjectures. The results below are partial. In particular we do not establish convergence of the full collection of tests.

Use [roots.md](roots.md) and put $q=2\pi/\Lambda$, $B=q+3$. Write $|p\rangle$ for the normalized Bethe state with total momentum $qp$, using the adjacent-positive convention. Define
$$
f_{p,m}=\frac{\Lambda}{N}\langle p+m|\hat\rho(0)|p\rangle
=\left\langle p+m\left|e^{iqm x_1}\right|p\right\rangle,\quad
v_{p,m}=\frac{E_{p+m}-E_p}{qm}.
$$
Here $1\le m<N$, $0\le p<N-m$. For the second equality use translation covariance, integrate against the matching character, and use permutation symmetry. In particular $|f|\le1$. There is no factor of the system size left in $v$ or $f$. Define the finite complex measure
$$
\nu_{N,m}=\frac{(-1)^m}{N}\sum_{p=0}^{N-1-m} f_{p,m}\,\delta_{v_{p,m}},
$$
zero when $m\ge N$. In the spatial convention $e^{-iqmy}$, its Fourier integral at $\tau$ is the coefficient
$c_{N,m}(\tau)=\int e^{iqmv\tau}\,d\nu_{N,m}(v)$ of the density normalized to mean one and centered at the original midpoint. The sign $(-1)^m$ accounts for that midpoint. In particular the time exponent has a **plus** sign. The zeroth coefficient is 1 and the opposite coefficient is its conjugate.

For each classical unit-mean profile $R_s$ and velocity $u(s)$ specified in the problem, put $b_m(s)=\Lambda^{-1}\int_0^\Lambda R_s(y)e^{iqmy}dy$ and $\nu_m=\int_0^1 b_m(s)\,\delta_{u(s)}ds$. This divides KMS (36) by $\Lambda$; both spatial signs agree for the even profile. The Fourier integral is then the same coefficient for the moving average. Each measure has total variation at most one. Their supports are uniformly compact at fixed $\Lambda$: the quantum support lies in $[-2B,2B]$ by the transfer bound; the classical velocity is bounded by its continuous branch formulas, with the limits at 0 and 1 used if needed. Indeed $u(s)=2qs-J$, $|J|=2\sqrt{R_1R_2R_3}$, and the roots are continuous on a compact elliptic-parameter interval bounded away from parameter 1.

**Theorem.** At each fixed $\Lambda>0$ the following are equivalent:

1. The stated density limit holds for every spatial point and every finite nonnegative time.
2. For each $m\ge1$ and integer $k\ge0$, $\int v^k\,d\nu_{N,m}\to\int v^k\,d\nu_m$.
3. The densities converge uniformly in space and on every compact real time interval, even in the norm of absolute summation of spatial Fourier coefficients, uniformly on each such time interval.

In item 1 it suffices to use a set of times with a finite accumulation point, e.g. $\{1/j:j\ge1\}$. No nondegeneracy of frequencies or estimates for times growing with $N$ are used.

## Uniform absolute tail before time cancellations

Let $\Pi_j$ project the first particle onto Fourier momentum $qj$. Let $a_{pj}=\|\Pi_j|p\rangle\|$. The repulsive interaction has nonnegative quadratic form, so by symmetry and the uniform rapidity bound,
$$
\sum_j a_{pj}^2=1,\quad
\sum_j j^2 a_{pj}^2\le E_p/(Nq^2)\le (B/q)^2.
$$
Set $d_j=(N^{-1}\sum_p a_{pj}^2)^{1/2}$, $K=B/q$, $C=1+\pi K/\sqrt3$. Cauchy–Schwarz on nonzero indices yields
$$
\sum_j d_j\le C,\qquad \sum_{|j|>l}d_j\le K\sqrt{2/l}\quad(l\ge1).
$$
The shift formula for $f$ and Cauchy–Schwarz in $p$ give
$$
\|\nu_{N,m}\|_{\rm TV}\le\frac1N\sum_p |f_{p,m}|
\le\frac1N\sum_{p=0}^{N-1-m}\sum_j a_{pj}a_{p+m,j+m}
\le\sum_j d_j d_{j+m}.
$$
Consequently the absolute contribution from **both signs**, beyond mode $2l$, is bounded for every integer $l\ge1$ by
$$
\boxed{\displaystyle
\frac2N\sum_{m>2l}\sum_{p=0}^{N-1-m}|f_{p,m}|
\le 2 C K\sqrt{2/l}.}
$$
Indeed $|i-j|>2l$ requires at least one index outside $[-l,l]$. The analogous sum over all modes including the constant is at most $C^2$. This controls arbitrary time phases and the absolute sum even before grouping pairs. Bounding each mode by a constant times $1/m$ separately would not suffice.

## Equivalence

Item 1 implies coefficient convergence at the stated times by bounded convergence using $C^2$. For fixed $m$, on a common compact interval containing both supports, the measures have weak-* convergent subsequences (the predual of continuous functions is separable). Any subsequential limit has the same Fourier integral as $\nu_m$ at the specified times. These integrals extend to entire functions by compact support. The identity theorem and derivatives at zero give equality of every moment, hence equality of measures by polynomial approximation. This proves item 2 for the full sequence.

Conversely, on a compact time interval, uniformly truncate the exponential series for any **fixed** $m$ using the common compact support. The total variation and the finitely many moment tests give uniform coefficient convergence. The absolute tail bound passes to every finite sum of limiting coefficients and then to the entire tail. Combining it with the fixed-mode convergence gives item 3. The classical density is continuous by the bounded continuous elliptic profiles and dominated convergence, so equality of coefficients identifies its represented function everywhere. Item 3 gives item 1.

## Check on the unweighted velocities

For fixed $m$ and $N>2m$, extend the definitions to $p=N$ by shifting all $p=0$ roots by $q$. Then $E_N-E_0=Nq^2$, and the transfer bound holds up to $p=N$. Telescoping gives
$$
\sum_{p=0}^{N-1-m}(E_{p+m}-E_p)
=\sum_{j=1}^m (E_{N-j}-E_{j-1}).
$$
The right side differs from $m(E_N-E_0)$ by at most $2Bq m^2$. Thus $|N^{-1}\sum_p v_{p,m}-q|\le2Bm/N$, in agreement with $\int_0^1u(s)\,ds=q$ by the paired winding branches. The factor $1/N$, rather than $1/(N-m)$, is intentional. This is unweighted and is **not** the $k=1$ test in item 2.
