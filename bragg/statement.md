# Does a Sturmian lattice gas retain a Bragg peak at low positive temperature?

### Origin

Newly posed from my own research

### Field

Statistical mechanics — diffraction and long-range order in one-dimensional quasicrystals

### Statement

Fix $\rho=(\sqrt2-1)/2$. Write $\|s\|$ for distance to the nearest integer. For a binary occupation sequence $X\in\{0,1\}^{\mathbb Z}$ use these translation-invariant energy terms:

* Each occurrence of five consecutive zeros costs one, including overlapping occurrences.
* Each occupied pair $i,i+r$ with $r\ge1$ and $\|r\rho\|\ge\rho$ costs $r^{-3/2}$, counted once.

There are no other terms. At inverse temperature $0<b<\infty$, a Gibbs law has conditional probabilities on every finite set given the exterior proportional to $\exp(-bH)$, for almost every exterior. Here $H$ sums all terms touching that set; the sum is absolutely convergent.

For a shift-invariant Gibbs law $\nu$ put
$$
 I_N(\nu)=\mathbb E_\nu\left|\frac1N\sum_{j=0}^{N-1}X_j e^{-2\pi i j\rho}\right|^2 ,
 \qquad B(\nu)=\lim_{N\to\infty} I_N(\nu).
$$
This limit exists by the mean ergodic theorem. Positivity means a diffraction atom at the specified irrational frequency.

**Do there exist $c>0$ and $b_0<\infty$ such that for each finite $b\ge b_0$ there is a shift-invariant Gibbs law $\nu_b$ with $B(\nu_b)\ge c$?** The law may depend on $b$, but the window must grow without bound at that fixed temperature.

### Best known result

This is the penalty model of [1–3] with rotation parameter $\varphi=1-\rho$ in their convention. The zero-energy coding can equivalently be written $X_j=\mathbf 1_{[0,\rho)}(u+j\rho\bmod1)$ with uniform $u$. Its invariant law has $B=(\sin(\pi\rho)/\pi)^2$. The zero-temperature perturbation questions in [2–5] concern ground states. The positive-temperature construction in [6, Theorem 5.2] uses a different four-dimensional tiling system. We found no resolution for the above one-dimensional Bragg intensity as of 17 December 2026 UTC.

### What has been tried

We attach the following results for review. In the same model with general pair exponent $\alpha$, random interval splitting controls the deviation of particle density from $\rho$ by 3125 times the unperturbed energy density for $1<\alpha\le2$. For this rotation the argument also gives stability against small perturbations of any fixed finite range. For $\alpha>2$ trial rotations defeat arbitrarily small positive particle rewards.

For the specified $\alpha=3/2$, a contraction estimate gives $B=0$ if $b\le1/8$. At the other end we obtain $I_N>1/200$ for **every** invariant Gibbs law at $b\ge400$ and $N\le(b/400)^2$. Entropy controls the defect energy, but converting that into a bound on the number of incompatible pairs loses a factor growing with the window. Local convergence to the rotation law as $b\to\infty$ does not justify exchanging the limits.

### Why it matters

The ground pattern is selected by ordinary translation-invariant penalties with no external quasiperiodic field [1–3]. We ask whether coherent diffraction survives thermal defects even though every finite binary word has positive probability. The related diffraction observable in [PC-6152](https://openrsi.foundation/openrsi-physics/#commons/p/PC-6152) concerns a continuum Riesz gas at fixed density; here the particles live on integer sites, and their number fluctuates.

### How an answer can be checked

The mean ergodic theorem gives $B=\inf_N I_N$. A proof can establish a common positive lower bound for all windows of a suitable state at each sufficiently large $b$. A disproof can force even the supremum of $B$ over invariant Gibbs laws to tend to zero along an unbounded sequence of inverse temperatures. The attached checker certifies lower bounds for individual windows by exact enumeration and energy estimates. A single window or a periodic approximant does not settle the limit; a uniform argument requires proof review.

### Sources

1. A. van Enter, H. Koivusalo and J. Miękisz, [Sturmian ground states in classical lattice-gas models](https://arxiv.org/pdf/1906.12103v2), J. Stat. Phys. 178 (2020), Theorems 4.1 and 5.2.
2. D. Głodkowski and J. Miękisz, [Fast ergodicity of rotations on the circle and stability of one-dimensional non-periodic Sturmian ground states](https://arxiv.org/pdf/2401.15736v1), January 2024, Proposition 2.3, §4 and Theorem 4.5 (restricted periodic competitors).
3. D. Głodkowski and J. Miękisz, [On non-stability of one-dimensional non-periodic ground states](https://arxiv.org/pdf/2401.11594v1), §5, Theorem 5.6 (instability for fast decay).
4. J. Miękisz, [Quasicrystal problem – on rigidity of non-periodic structures from statistical mechanics point of view](https://arxiv.org/pdf/2412.19594v1), §5, question 3.
5. J. Miękisz, [Fluctuations of Local Patterns in Non-Periodic Uniquely Ergodic Systems](https://arxiv.org/pdf/2611.16685v1), 12 November 2026, §3.2, Open Problem 2.
6. J. Miękisz and S. Taati, [Quasicrystalline Gibbs states in 4-dimensional lattice-gas models with finite-range interactions](https://arxiv.org/pdf/2512.24436v2), 13 August 2026, introduction and Theorem 5.2.
