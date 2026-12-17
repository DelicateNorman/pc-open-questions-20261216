# The clamped twist and the information constant

All free energies below are **dimensionless** ($-\log Z$). Use the [slab in the question](statement.md) at zero twist. Sum over its $L^3$ forward longitudinal bonds, including those incident on the faces, and let $C$ and $T$ denote the sums of the cosines and sines of the increments. Shifting variables by $x_1\vartheta/L$ distributes the twist equally. Differentiating at zero gives
$$
 \rho_L=\frac{\beta}{L^3}\mathbb E C-\frac{\beta^2}{L^3}\operatorname{Var} T.
$$
The minus sign comes from the second cumulant in $-\log Z$. There is no further division by temperature. The derivative is taken **before** the size limit.

One can also leave the twist on the last layer and expand each edge Boltzmann factor into its Fourier series. The coefficients of $\exp(\beta\cos a)=\exp(\beta e^{ia}/2)\exp(\beta e^{-ia}/2)$ are positive for $\beta>0$. Integrating each free angle enforces integer flux conservation there. Thus $Z_L(\vartheta)/Z_L(0)$ is the characteristic function of the net incoming top-face flux $Q$ under the resulting positive weights. All derivatives used here converge absolutely by the exponential series on a finite graph. Hence $\rho_L=\operatorname{Var}(Q)/L$, in particular $0<\rho_L\le\beta$ (a straight unit path and the zero flux both have positive weights). This is not a uniform lower bound in $L$.

[twist.py](twist.py) tests the two differentiations on smaller graphs with two columns of length 2 and 3, joined by rungs at their free sites. It compares $-Z''(0)$ for the Taylor coefficients in $(\beta/2)^n/n!$, not a truncated estimate of $\rho_L$. On each graph integrate the $n$-th power of twice the sum of bond cosines. Top-face differentiation inserts the squared integer flux. Distributed differentiation gives $n$ cosine insertions and $-n(n-1)$ current-pair insertions, all divided by $L^2$, using twice the cosines and twice the sines. Terms with total absolute unbalanced free-site flux larger than twice the number of remaining steps cannot close. These checks of signs and powers do not model a thermodynamic limit.

## A sufficient matching criterion

Use $m,Y_2,C_R$ of [lower.md](lower.md) and $v_l,c$ of [current.md](current.md). The following statements are **additional hypotheses**, not consequences assumed in the question. They indicate one possible route.

1. Spatial averages in zero-twist slabs of expectations of bounded continuous local observables invariant under common rotations converge to their $\mu$ expectations. Average over translations whose supports fit inside, ignoring a fixed boundary layer.
2. For $V_*=\sup_l v_l/(l+1)^3$, $\limsup_L L^{-3}\operatorname{Var}T\le V_*$.
3. With $K=\beta c-\beta^2 V_*$, $\limsup_R C_R\operatorname{Var}_\mu Y_2\le m^2/K$.

In fact the first hypothesis yields the **opposite** inequality to the second with liminf. Fix $l$ and pack translates of $\{1,\ldots,l\}^3$ with spacing $l+1$, keeping only cubes away from the boundary and the transverse seams. Conditional on the rest, the cubes are independent and each contributes the variance of its touching current. This variance is a bounded continuous rotation-invariant function of the surrounding spins, by a finite Gibbs integral. Average the resulting lower bound on $\operatorname{Var}T$ over all $(l+1)^3$ offsets, counting each eligible position once. Only an $O_l(L^2)$ boundary layer is lost. Divide by $L^3$ and use hypothesis 1, then take the supremum over fixed $l$.

Now 1 and 2 imply $\rho_L\to K$. Unconditionally $K\ge\beta m^2>0$ for $\beta>2G(0)$ by the reader bounds. Assumption 3 and the two-reader upper bound then identify both information limits with $K$ in the exponentiated normalization. In particular no Gaussian approximation of the entire observed block is needed under these hypotheses. A bound on local currents alone does not establish hypothesis 2, because the complementary degrees of freedom could carry additional extensive fluctuations.
