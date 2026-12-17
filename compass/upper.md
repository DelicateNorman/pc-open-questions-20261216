# A finite upper bound with the two-reader constant

Let $J_R$ be the Fisher information for a rotation angle in one full block under $\mu$, evaluated at zero (by equivariance it is independent of the angle). Every finite spin marginal has a smooth strictly positive density by integrating its finite-volume conditional Gibbs density over the boundary. All derivatives needed below are bounded for each fixed block.

## Posterior convolution

Each block can be described by the angle $A$ of its center spin and relative angles $B$ of all other spins. Conditional on $B=b$ in the **unrotated** law, let $f_b$ be the Lebesgue density of $A$ on the circle. With $J(f)=\int f'^2/f$, the average of $J(f_b)$ is exactly $J_R$: the parameter translates only the angular coordinate.

For two independent draws with the same extra uniform rotation, the relative configurations $B,B'$ remain independent and each single rotated center angle is uniform even given both. Conditional on $b,b'$, the rotated first center is independent of the angle difference. The difference has density $p=f_b*\check f_{b'}$, where $\check f(s)=f(-s)$. By the mutual information chain rule and data processing for independent private postprocessing,
$$
 M_R\le I(\text{full block};\text{full block}')=
 \log(2\pi)-\mathbb E h(p).
$$
Here $h$ is differential entropy against length. The score of a sum modulo $2\pi$ is the conditional expectation of either summand's score given the sum (differentiate the convolution). Use their half-sum, Jensen and independence of the centered scores to get $J(p)\le[J(f_b)+J(f_{b'})]/4$. Thus $\mathbb E J(p)\le J_R/2$.

## Lifting the density to the line

Fix $0<w<2\pi$. An arc of length $w$ has $p$-mass at most $w/(2\pi)$ by averaging the origin. Put it at $[0,w]$. Lift to a density $p_*$ on $[0,2\pi+w]$ by retaining all mass on $[w,2\pi]$ and splitting each $s\in[0,w]$ between $s$ and $s+2\pi$ with probabilities $\sin^2(\pi s/(2w))$ and $\cos^2(\pi s/(2w))$. Extend by zero elsewhere. The square root is in $H^1(\mathbb R)$. The entropy increases by at most the mass of that arc times $\log 2$. In $4\int |(\sqrt{p_*})'|^2$ the mixed sine/cosine terms cancel, so the Fisher increase is exactly $\pi^2/w^2$ times the arc mass, at most $\pi/(2w)$.

The one-dimensional Euclidean entropy-power/Fisher inequality [3, (11)] gives $h(p_*)\ge\tfrac12\log(2\pi e/J(p_*))$. This version applies to compactly supported densities with the stated finite Fisher information (equivalently apply the Gaussian log-Sobolev inequality to the square root relative to a Gaussian, optimizing its variance). Consequently
$$
 h(p)\ge\tfrac12\log\frac{2\pi e}{J(p)+\pi/(2w)}
              -\frac{w\log 2}{2\pi}.
$$
This is a pointwise assertion for every conditional density, so no common choice of cut needs to be made. Averaging and using concavity of the logarithm yields
$$
 M_R\le\tfrac12\log\left[\frac{\pi}{e}(J_R+\pi/w)\right]
            +\frac{w\log 2}{2\pi}.
$$
For example $w=R^{-1/2}$ gives
$$
 \limsup_{R\to\infty}\frac{e\,\exp(2M_R)}{\pi\kappa R}
 \le\limsup_{R\to\infty}J_R/(\kappa R).
$$
The [spatial estimate](current.md) bounds the last ratio.
