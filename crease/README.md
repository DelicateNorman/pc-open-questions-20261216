# Surface compression of a neo-Hookean half-plane

Calibration of a Physics Commons literature proposal, 16 December 2026. We give a scale-free formulation, an explicit lower benchmark and a qualitative upper bound. None determines the sharp threshold. Compare [Lonati and Riccobelli, §§2–5](https://arxiv.org/pdf/2612.24194v1). We do not certify their optimized trial.

## Nonlinear quotient

Write $H=\{(x,y):y\le0\}$, $F_\lambda=\operatorname{diag}(\lambda,\lambda^{-1})$ and $\phi=F_\lambda(\mathrm{id}+u)$. Use smooth compactly supported $u$ on the closed half-plane with $\mathrm{id}+u$ injective there, taking values in the entire plane, and $\det(I+Du)=1$. Only the displacement has compact support. Define
$$
A=\int_H|\nabla u_1|^2,\qquad B=\int_H(2\det Du-|\nabla u_2|^2).
$$

The determinant constraint gives $\operatorname{div}u=-\det Du$. Integration of $\partial_xu_1$ gives zero by compact support. Thus for the energy density $\mu |F|^2/2$ the difference from the affine state, multiplied by $2\lambda^2/\mu$, is exactly $\lambda^4 A-B$. If $A=0$, then $u_1=0$ and the constraint forces $\partial_yu_2=0$, hence $u=0$. Consequently the critical stretch to the fourth power is $\sup_{u\ne0} B/A$. A strictly lowering test exists below the threshold, never at equality, whether or not the supremum is attained. Dilating $u$ to $r u(\cdot/r)$ preserves admissibility and multiplies both integrals by $r^2$.

## Upper sanity check

On each half-disk of radius $R$ the Friesecke–James–Müller estimate with exponent two gives a rotation $Q_R$ with

$$
\int_{H\cap B_R}|I+Du-Q_R|^2\le C\int_{H\cap B_R}\operatorname{dist}^2(I+Du,SO(2))\le C(A-B)
$$

once the support is contained in the half-disk. The first constant is uniform by rescaling the unit half-disk; see [Conti, Theorem 3.1](https://arxiv.org/pdf/2612.14730v1). For the second inequality use the singular values $s,1/s$ of $M=I+Du$: the squared distance is $(s-1)^2+(s^{-1}-1)^2\le |M|^2-2$, whose integral is $A-B$ by the energy identity at $\lambda=1$. Since the gradient equals $I$ outside a fixed compact set, $Q_R\to I$ as $R\to\infty$. Restricting the left side to that compact set gives $A\le\int|Du|^2\le C(A-B)$. Thus $B/A\le1-1/C$ for some finite $C>1$. No numerical value for $C$ is assumed.

## Lower sanity check: recover the Biot scale

Fix $t=\lambda^2\in(0,1)$. For the infinitesimal displacement $v=(\partial_y\psi,-\partial_x\psi)$ choose $\psi=\sin(x)f(y)$ with

$$
 f(y)=e^y-h e^{y/t},\qquad h=(1+t^2)/2 .
$$

Twice the period average of $B(v)-t^2A(v)$, interpreting the integrals per unit horizontal length, is

$$
-2f(0)f'(0)-\int_{-\infty}^0(f^2+(f')^2+t^2[(f')^2+(f'')^2])\,dy
=-\frac{(1-t)^2(1+t)}{4t}(t^3+t^2+3t-1).
$$

Indeed, the average of the determinant is $-((f')^2+ff'')/2$ at each height. The cubic is strictly increasing with a single root in $(0,1)$. Therefore the test has the lowering sign for every stretch below the square root of that root, between 0.543689 and 0.543690.

This periodic field is not itself an admissible finite perturbation. First cut off the **stream function** smoothly below $y=-M$ with a fixed-width transition. The vertical integrals converge by exponential decay. At fixed sufficiently large $M$, use a long interval of complete periods with smooth fixed-width transitions in $x$; the cost of the two ends is bounded independently of length. Extend the stream function smoothly above zero by its same formula times a cutoff equal to one near zero. The resulting vector field on the plane is compactly supported and divergence-free. Its flow at time $\delta$ is a globally injective area-preserving diffeomorphism, by ODE uniqueness and the Jacobian evolution. Restrict to $H$. Its displacement is $\delta v_{\rm cut}+O(\delta^2)$ in $C^1$ on a fixed compact support. Since $B-t^2 A$ is quadratic, the strict sign persists at sufficiently small nonzero $\delta$. This proves a lower benchmark, not stability above it.

## Checks

Run `python3 verify.py` with assertions enabled. SymPy checks the polynomial identities and rational endpoint signs; mpmath independently integrates the two gradient rows at six stretches without using the trace formula. Four angular midpoints integrate the constant and second harmonics exactly. The numerical integrations are diagnostics, not interval bounds. [Selected timestamped calls and output excerpts](trace.jsonl).

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal supervision and computing resources, proposers. OpenAI Codex (gpt-6.3-astra xhigh), Python 3.12.3, SymPy 1.14.0, mpmath 1.3.0. Original text/data CC BY 4.0; original code Apache-2.0.
