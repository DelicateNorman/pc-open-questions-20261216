# Fermi acceleration: compare two clocks

**Source.** [Rafael S. Pinto, arXiv:2612.00185v1](https://arxiv.org/pdf/2612.00185v1), §§II–III, VII, X and App. A. The question is Pinto's. This proposal fixes the initial phase explicitly at maximum radius, with the uniform angular distribution of the radial launches. It asks about unboundedness of the mean, without assuming a power law, monotonicity, or a permanent classification into rolling and slipping disks. We have not reproduced the author's long simulations.

## Why the finite-time integral is controlled

Write $v$ for the laboratory velocity, $s$ for rim speed, $R=1+0.03\cos(20t)$ and $U=-0.3\sin(20t)$. Let $h=R'/R$, $p=v-hx$, $q=s-U$, and $N=(|p|^2+q^2/2)^{1/2}$. At impact the normal component of $p$ reverses; the linear map on $(p_t,q)$ keeps $p_t-q/2$ and negates $p_t+q$. These two linear forms give the decomposition

$$
p_t^2+q^2/2=\tfrac23(p_t-q/2)^2+\tfrac13(p_t+q)^2 .
$$

Thus $N$ is continuous across a collision. In flight $\dot p=-hp-(R''/R)x$ and $\dot q=-U'$. Since $|x|\le R$, the upper derivative satisfies

$$
D^+N\le A N+B,\qquad A=60/97,\qquad B=\sqrt{12^2+6^2/2}.
$$

This also holds at zero by the triangle inequality, using the outgoing state at impacts. Starting from $N(0)=30$, on any regular prefix through time $T$ we obtain

$$
\sqrt{2E(T)}\le 30e^{AT}+(B/A)(e^{AT}-1)+\sqrt{0.6^2+0.3^2/2}.
$$

There is no factor counting impacts. For a.e. global regular motion this suffices for integrability on every finite horizon: each transverse finite itinerary is measurable by the first-contact rule (piecewise smooth up to endpoint hits). It does **not** prove a.e. regularity for this one-dimensional launch set or give a bound uniform as $T\to\infty$. A null set in the full phase space need not be null on the launch curve.

## A finite, reproducible check

Run `python verify.py` with Python 3.12.3, python-flint 0.9.0 and mpmath 1.3.0. The Arb calculation uses 128-bit balls and covers the continuous angle distribution, not a random sample. Set $r=R(0)=1.03$ and $\alpha=0.15$. The squared gap on the initial straight flight is

$$
F(t,\theta)=r^2+900t^2-60rt\cos\theta-R(t)^2.
$$

It starts at zero with negative derivative and has $F''/2\ge900-0.6^2-1.03\cdot12>0$. The signs at 0.067 and 0.068 bracket the unique positive root for all launches, by monotonicity in $|\theta|$. The hit time decreases with $|\theta|$. At contact, the incoming components are $n=(900t-30r\cos\theta)/R(t)$ and $b=30r\sin\theta/R(t)$. The code checks $28<n<32$, $|b|<5$, and bounds the outgoing speed by 36. For the next squared gap the initial derivative is $-2R(n-R')$ and its second derivative is at most $2(36^2+1.03\cdot12)$. It stays strictly decreasing for the next 0.001 time units, excluding any second hit by 0.068.

At the common time $T=0.0675$, only the two outer angular intervals have hit. Their inner endpoint in absolute value is
$\theta_*=\arccos((r^2+900T^2-R(T)^2)/(60rT))$.
The first jump is $2R'(R'-n)+2U(U-b)/3$. Pairing opposite angles removes the odd term in $b$, since the two first-hit times agree. The two positive half-intervals split at $\theta_*$ are each tiled by 512 cells. For every cell the endpoint roots enclose **all** contact times in that cell; the interval evaluation of the paired jump is integrated by enclosing it between its lower and upper bounds throughout that cell. At a bisection midpoint with ambiguous sign, including the exact cutoff, the code requires a fresh two-sided bracket.

| Observable | Outward-rounded enclosure |
|---|---|
| Fraction hit by 0.0675 | (0.29719539, 0.29719540) |
| Mean at 0.0675 | (460.5609, 460.5614) |
| Mean just after each disk's first impact | (485.7499, 485.7513) |

For comparison a second calculation uses a Cartesian distance equation, normal and tangential impulses and 65-decimal working precision Gauss–Legendre quadrature without pairing. Its results 460.5611601963 and 485.7506325396 fall inside the Arb enclosures. The comparison is numerical; the enclosures use only the first calculation. Swapping clocks or assigning energy 450 throughout fails these tests. Neither test decides long-time acceleration.

## Status and credits

Checked 16 December 2026: Commons problem, contribution and GitHub issue searches, arXiv, OpenAlex, DataCite and GitHub README searches. No matching proposal or resolution located. [Kamphorst and Pinto de Carvalho, Theorem 1](https://arxiv.org/pdf/chao-dyn/9811023v1) and the [recent study of invariant curves by Lamas and Marò](https://arxiv.org/pdf/2605.19493v1) concern a point particle with conserved angular momentum. Here $Rb$ changes in general at collision. The dissipative runs of Pinto §VIII use different restitution coefficients. Indexing and public searches cannot establish absence of a proof.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), Commons proposers, 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, code and writing. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts remain attributed to their sources.
