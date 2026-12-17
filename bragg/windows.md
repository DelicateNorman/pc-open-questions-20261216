# What a finite diffraction signal certifies

Use [the proposed model](statement.md) with $\alpha=3/2$. Let $\nu$ be any shift-invariant Gibbs law at inverse temperature $b>0$. Write $I_N$ for the expected squared modulus of the normalized Fourier sum in the question before taking its limit, and $E=E_{3/2}$ for the mean energy per site.

## Temperature and window length

First,
$$
 E\le \frac{\log 2}{b}<\frac{7}{10b}.
$$
Condition on the outside of an interval of $n$ sites. The conditional expected interaction energy touching that interval is at most the energy of any one filling plus $n\log 2/b$ by the finite Gibbs formula and the entropy bound. Put a legal rotation coding inside. Its internal cost vanishes. Boundary costs are at most $8+2\sum_r\min(n,r)r^{-3/2}=o(n)$, uniformly in the exterior. All terms are nonnegative, so this also bounds the expected internal energy after adding the entropy term. Divide by $n$ and pass to the limit by summability. One can check $\log 2<7/10$ by the first four terms for $\exp(7/10)$.

With $K=\sum_{j=0}^{N-1}X_j$, an occupied pair at unpenalized separation contributes a cosine at least $\cos(2\pi\rho)>1/4$ (use $\rho<5/24$). At a penalized separation we may lose at most $5/4$ compared with that baseline. Let $R$ be the number of internal penalized pairs. Then
$$
 I_N\ge\frac{\mathbb E K^2}{4N^2}-\frac{5\mathbb E R}{2N^2}
 \ge \frac{(1-E)_+^2}{100}-\frac52\sqrt{N}\, E .
$$
Indeed $5\mathbb E X_0\ge1-\Pr(00000)\ge1-E$, and $\mathbb E R\le N^{3/2}N E$. In particular
$$
 I_N>1/200\quad\text{if } b\ge400,\quad 1\le N\le(b/400)^2.
$$
At each fixed finite $b$ this estimate eventually becomes vacuous.

For small windows [verify.py](verify.py) checks a stronger sufficient condition. Let $I_N(w)$ be the squared modulus on one word, and $H_N(w)$ its internal energy. For a nonnegative weight $t$,
$$
 I_N\ \ge\ \min_w[I_N(w)+t H_N(w)]-t\,7N/(10b).
$$
This follows by averaging because $\mathbb E H_N\le NE$. The checker uses lower bounds in the minimum: round $r^{1/2}$ up in each pair denominator, and bound each cosine below by the better of the baseline above ($-1$ on penalized pairs) and $1-20d^2$, where $d$ bounds $\|r\rho\|$ from above. This uses $2\pi^2<20$. A square-root bracket with denominator $10^9$ and the exact nearest integer give $d$. For [window.json](window.json) it gives $I_{10}>0.016$ at $b=100$.

## The two orders of limits

Gibbs laws exist at every finite $b$: take a subsequential limit of the averages of large-volume laws translated so the origin samples a uniform interior site. Shift errors and the proportion of sites within a fixed distance of the boundary tend to zero. Absolute summability makes every fixed finite-region conditional kernel continuous in the exterior by uniform tail approximation. The conditional identities against cylinder tests thus pass to the limit.

As $b\to\infty$ any sequence of invariant Gibbs laws converges locally to the rotation law. Indeed every subsequential limit has zero energy by the bound above; each nonnegative individual penalty has expectation zero, and [stability.md](stability.md) proves uniqueness among invariant zero-energy laws. At each fixed $N$ this gives convergence of $I_N$ to the ground value.

For the ground state the large-$N$ peak is $(\sin(\pi\rho)/\pi)^2$, by integrating the first Fourier mode of the indicator of the coding interval. Equidistribution applies to that interval times the character. In fact we also have a direct arbitrary-window estimate for convergence to the ground pattern at a fixed size: the chance of any forbidden pattern inside the window padded by four at each end is at most $(N+8)^{5/2} E$ by the minimum internal penalty and the mean energy estimate. Absence of such patterns implies a legal central word; the probability bound alone does not identify its distribution.

Under any invariant law let $V$ be the unitary shift on square-integrable observables multiplied by $\exp(-2\pi i\rho)$. The mean ergodic theorem shows
$$
 \lim_N I_N=\|\operatorname{proj}_{\ker(I-V)} X_0\|^2=\inf_N I_N .
$$
Indeed the projection is unchanged by the averages and their orthogonal parts go to zero. This is why a bound for **every** window, at fixed $b$ and for a single law, suffices. For fixed $b$ one can also use nested compactness: if for every $k$ there is an invariant Gibbs law satisfying $I_N\ge c$ simultaneously for $1\le N\le k$, then a single such law works for all $N$. The tests here only reach finite $k$.
