# Radial pressure: exact constant for the dominated pairing

Use [the kernel notation](energy.md). For rotation-invariant positive pressure $p$, no symmetry of $q$ is required for the following estimate:
$$
 |M(p,q)|\le \frac{f}{2S}P(p),\qquad
 S=\sum_{j=0}^\infty\frac{b_j^2}{4j+1},\qquad
 b_j=4^{-j}\binom{2j}{j}.
$$
It holds also for the defects along sequences of such pressures. We establish sharpness for the **dominated fields**, not for the contact equations.

## Angular integration

Write $m$ for the radial pushforward of $p$ (so ring angles have normalized uniform measure), and $h$ for the signed pushforward of $e_r\cdot q$, with $|h|\le f m$. There is no radial atom: the origin cannot carry mass, and uniform positive mass on a circle would have infinite $K$-energy by a logarithmic divergence. For $r>s$ the angular mean of $1/|r-se^{i\theta}|$ is
$$
 \frac1r\sum_{j\ge0} b_j^2(s/r)^{2j}
$$
by multiplying the two binomial series of exponent $-1/2$. The angular mean of $(y-x)/|y-x|^2$ over $|x|=s$, for fixed $|y|=r$, is $e_r(y)/r$ for $r>s$ and zero for $r<s$: differentiate the angular mean $\log\max(r,s)$ of the log distance in $y$, obtained by the power series for the logarithm. Therefore
$$
 M=\int_{s<r}\frac{dm(s)\,dh(r)}r,\quad
 |M|\le f E_0/2,\qquad
 P=\sum_{j\ge0} b_j^2 E_j,
$$
where
$$
 E_j=\iint\frac{(\min(r,s)/\max(r,s))^{2j}}{\max(r,s)}\,dm(r)dm(s).
$$
The series uses Tonelli; the mixed integral is absolutely integrable before angular averaging. The sign corresponds to outward radial $q$ giving positive $M$.

## A log-radius inequality

Push $r^{-1/2}dm(r)$ forward under $x=\log r$ to a measure $\eta$. Then $E_j$ is its quadratic form with kernel $\exp(-a_j|x-y|)$, $a_j=2j+1/2$. For a finite truncation in log radius the measure is finite. The Fourier multiplier $2a_j/(a_j^2+\xi^2)$ is integrable and at least $1/(4j+1)$ times the multiplier at $j=0$ (minimum ratio at $\xi=0$). Fourier inversion and integration against the finite measure give $E_j\ge E_0/(4j+1)$ for that truncation. Increase the truncations to the whole line and apply monotone convergence. This proves $P\ge S E_0$.

For the defect estimate, multiply both $p_i$ and $q_i$ by the same continuous radial cutoff equal to one on $[0,\epsilon]$ and zero beyond $2\epsilon$, bounded between zero and one. Apply the proved individual bound. The mixed integral lost by cutting off converges to the corresponding lost integral of the limit at fixed $\epsilon$: use its radial formula above, in which the lost kernel is bounded and its only possible discontinuity is at $r=s$. The absolute product measures are dominated by $f m_i\otimes m_i$ which converge after removing the factor $f$ to $m\otimes m$, giving zero diagonal mass. More explicitly, omit a narrow diagonal strip with a continuous cutoff and use weak convergence away from it; bound the omitted part using the closed strip for the positive products. The $h_i$ converge by the same test-function argument near the origin, which has zero limiting mass.

For $P$ the lost integrand in the original coordinates is nonnegative lower semicontinuous (assign zero on diagonal points with vanishing factor, infinity at the remaining diagonal points). Thus its liminf is at least the lost integral of the limit, by weak convergence of positive products. The limsup of retained $P$ is at most $P_d$ plus the retained limit energy. Send $\epsilon$ to zero: both retained limit integrals vanish by absolute integrability. This gives $|M_d|\le fP_d/(2S)$ even if energy also concentrates along circles away from the origin.

## Sharpness and limitations

Take $d\eta=dx$ on $[-T,0]$ and zero elsewhere, i.e. $dm(r)=r^{-1/2}dr$ on $[e^{-T},1]$, and take $q=f e_r p$. Direct integration gives
$$
 E_j=2T/a_j-2(1-e^{-a_j T})/a_j^2,\qquad
 M=fE_0/2 .
$$
Since $E_j/T\le 2/a_j$ and $b_j^2\le1/(3j+1)$ by induction, dominated convergence gives $P/T\to4S$ and $M/T\to2f$. Normalize both fields by $\sqrt P$ (divide), and dilate toward the origin, multiplying each pushed-forward measure under $x\mapsto\epsilon x$ by $\sqrt\epsilon$. This keeps all the energies unchanged by homogeneity. The masses tend to zero and the energy norms remain bounded, so the normalized measures converge weakly to zero in the dual spaces by density of smooth tests. These are also extremizing defects.

Consequently at $f=2S a/b$ no strictly negative bound $-aP_d+bM_d\le-cP_d$, $c>0$, follows solely from radial pressure and domination. Above that value it can even be positive. These fields need not solve the frozen minimization problem with fixed data. They do not establish nonexistence.
