# Joint shrinking-ring limit for the time-dependent density

**Partial theorem.** Let $N\to\infty$, $N\Lambda^4\to0$, $q=2\pi/\Lambda$. Write $R_N$ for the quantum profile and $R_{\rm av}$ for the moving classical average in the proposal. Then **both**
$$
R_N(q\tau+z/q,\tau),\qquad R_{\rm av}(q\tau+z/q,\tau)
$$
converge uniformly for all $z\in\mathbb R$ and $\tau$ in compact real intervals to
$$
1-2\int_0^1\sqrt{s(1-s)}\cos\!\left(z-2(1-2s)\tau\right)\,ds .
$$
In particular the initial central value tends to $1-\pi/4$. The coordinate follows the mean velocity and resolves the shrinking period. This proves agreement along these sequences, **not** at any fixed $\Lambda>0$. The fixed-particle expansion and static classical profile in [KMS Appendix B.3](https://arxiv.org/pdf/2611.25343v1) motivate the limit; below we use uniform estimates for the quantum side and also track the first correction to the classical speed.

**Quantum.** By [the Fourier expansion](reduction.md) the first harmonic contributes
$$
-\frac2N\sum_{p=0}^{N-2} f_{p,1}\cos\!\left(z-(E_{p+1}-E_p-q^2)\tau\right).
$$
By [contact.md](contact.md) all higher harmonics are $O(q^{-2})$ in total, while replacing the first-harmonic weights by $\sqrt{(N-p)(p+1)}/N$ costs at most $48\sqrt N/q^2=o(1)$ in the full profile. By [spacing.md](spacing.md) the frequency in parentheses is $2(1-2p/N)+O(1/N+1/q^2)$, with a uniform constant. The weights differ from $\sqrt{s(1-s)}$ at $s=p/N$ by at most $N^{-1/2}$. Uniform Riemann convergence on the compact angle-time domain now proves the claim; the omitted last grid point has weight at most $1/N$ after normalization.

**Classical.** Write $a,b,d$ for the three density roots in increasing order, $m$ for the elliptic parameter and $K,E$ for the complete elliptic integrals. On $0\le s<1/2$ let $r$ denote the spatial mean of $1/R_s$; write $D=\sqrt{abd}$. Then
$$
s=D(r-1)/q,\qquad u=2Dr .
$$
From $4K(K-E)\le\Lambda^2$, the integral definitions give $m=O(\Lambda^2)$ (use $K\ge\pi/2$, $K-E\ge m\pi/4$). Set $\beta=q^2m/8$. Uniformly on this parameter range,
$$
a=1-\beta+O(q^{-2}),\quad b=1+\beta+O(q^{-2}),\quad
d=1+4KE/\Lambda^2=q^2/4+1+O(q^{-2})
$$
by $K=(\pi/2)(1+m/4+O(m^2))$ and $E=(\pi/2)(1-m/4+O(m^2))$.

To retain the finite frequency shift, change variables to Jacobi amplitude $\theta$ and average over $[0,\pi/2]$. If $\mathbb E_*$ denotes probability weighting proportional to $(a\cos^2\theta+b\sin^2\theta)^{-1}$, then
$$
\sqrt{ab}\,r=\frac{\pi}{2K}\mathbb E_* (1-m\sin^2\theta)^{-1/2}
=1+\frac m2\left(\frac{\sqrt a}{\sqrt a+\sqrt b}-\frac12\right)+O(m^2).
$$
Indeed the normalizing integral is $\pi/(2\sqrt{ab})$ by the tangent substitution, and integrating the denominator against this probability gives $\mathbb E_*\sin^2\theta=\sqrt a/(\sqrt a+\sqrt b)$ (also true at $a=b$). The Taylor remainder is uniform because the weight is a probability measure, even when $a$ is small.

Along any subsequence where $\beta\to\beta_0\in[0,1]$ we obtain $s=(1-\sqrt{1-\beta_0^2})/2$ from $s=(\sqrt d/q)(\sqrt{ab}\,r-\sqrt{ab})$. Thus $\beta_0=2\sqrt{s(1-s)}$ uniquely. Further,
$$
q(u-q)\to 2+4\beta_0\left(\frac{\sqrt{1-\beta_0}}{\sqrt{1-\beta_0}+\sqrt{1+\beta_0}}-\frac12\right)
=2(1-2s).
$$
For $s=1/2$ use $a=0$, $\beta\to1$, $u=q$ directly. For $s>1/2$ use $u(1-s)=2q-u(s)$ and the identical profile. Finally $m\kappa^2\to2\beta_0$, $\kappa/q=K/\pi\to1/2$, and the Jacobi sine tends to the ordinary sine on compact arguments, by inversion of the elliptic integral. Hence $R_s(z/q)\to 1-\beta_0\cos z$ uniformly over one period, for each fixed $s$. The frequency limit gives convergence uniform in angle and compact times for each such $s$. Since $0\le R_s\le b$ is uniformly bounded for large $q$, integrate the supremum of the error by dominated convergence.
