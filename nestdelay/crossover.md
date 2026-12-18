# The nested crossover

Let $\lambda_m\to\lambda\ge0$, $\lambda_m\ge0$. With the notation of [fold.md](fold.md) we submit
$$
 \lim_{m\to\infty} F_m(\lambda_m/m^2)=
 \Phi(\lambda)= E\left[\frac1{h(B)}\right],\qquad
 h(B)=\int_{S^2}\exp(\lambda Z_n(B))\,d\nu(n),
$$
where $B$ is standard three-dimensional Brownian motion on $[0,1]$, $\nu$ uniform probability, and
$$
 Z_n(B)=\tfrac12\int_0^1(|B|^2-(n\cdot B)^2)\,dt .
$$
It is the average over axes **inside** the reciprocal. The claim is only for bounded converging scaled arguments.

**Upper bound.** Drop all photon sectors beyond order $k$. Positivity increases the inverse under this truncation. For the compressed inverse the fixed-degree result of [gaussian.md](gaussian.md) gives the upper bound $E[1/h_k]$ on the limsup, with $h_k$ the spherical mean of the degree-$k$ exponential partial sum. Now $h_k\uparrow h$ and $0\le1/h_k\le1$. This step does not require $E h<\infty$.

**Lower bound.** Fix a cutoff $K$ as in [radial.md](radial.md), with limiting event $C=\{\sup|B|\le K\}$ of positive probability. For any rotation-invariant cylinder polynomial $p$ use $T_m=E_m p_m E_m$ with the realization averaged to be invariant. This vector belongs to the allowed space and has bounded Hilbert–Schmidt norm. By the mixed moment result,
$$
 \tau_m(T_m)\to E[1_C p],\qquad
 \langle T_m,H_{m,k}T_m\rangle\to E[1_C |p|^2 h_k]
$$
for each fixed truncation $H_{m,k}$. On this two-sided cutoff the word bound of [radial.md](radial.md) controls the omitted quadratic form by
$$
 \|T_m\|_2^2\sum_{j>k}(\lambda_m K^2/2)^j/j!,
$$
since each $R_i^2$ is at most $K^2m/4$ there and there are $m$ prefixes per side in the majorant. The bound tends to zero uniformly in $m$ as $k\to\infty$. Thus the denominator in the variational principle (2) tends to $E[1_C|p|^2 h]$. On $C$ the weight is at most $\exp(\lambda K^2/2)$. Approximate $1_C/h$ in $L^2$ by rotation-invariant cylinder polynomials, take the variational quotient, and obtain $\liminf F_m\ge E[1_C/h]$. Let $K$ grow through continuity points. This proves the formula.

## Response and the independent-layer expression

Write $S=\int |B|^2$. A spherical average gives $\overline Z=S/3$. Taylor expansion of the reciprocal at zero yields
$$
 \Phi(\lambda)=1-\lambda/2+(11/72)\lambda^2+O(\lambda^3).
$$
Indeed $ES=3/2$, $ES^2=13/4$ by Gaussian pairing, and $E\overline{Z^2}=5/12$ since $Z$ at a fixed axis is half the sum of two integrated Brownian squares. Thus the coefficient is $13/36-5/24$. The third derivative of the reciprocal is bounded by a constant times $S^3$ on the nonnegative axis: $h^{(j)}/h\le(S/2)^j$ and $1/h\le1$. This justifies the expectation expansion without appealing to a uniform Taylor remainder of the finite chains. [Finite coefficients](series.md) give a separate check.

In (63) of [the source](https://arxiv.org/abs/2612.08708v1) before fitting, the independent-layer approximation is $\mathrm{sech}(m\theta)$, $\cosh\theta=1+\delta/2$, hence tends to $\mathrm{sech}(\sqrt\lambda)$ with quadratic coefficient $5/24$. Even a constant positive rescaling of $m$ cannot give the entire limiting function: the slope forces the scale to be one. This comparison concerns an approximation labeled as such by the authors.

## Iterated rate

We also obtain
$$
 -\log\Phi(\lambda)=\sqrt{3/2}\,\sqrt\lambda+O(1+\lambda^{1/4}) .
$$
Jensen in the axes gives $\Phi\le L=E\exp(-\lambda S/3)=\cosh(\sqrt{2\lambda/3})^{-3/2}$. For the last identity the covariance kernel $\min(s,t)$ has eigenvalues $[(k-\tfrac12)\pi]^{-2}$, $k\ge1$, by differentiating twice with Dirichlet condition at zero and Neumann at one. Integrate each Gaussian coordinate and use the Euler product for cosh.

Tilt Brownian law by $\exp(-\lambda S/3)/L$. Under this probability the three components remain independent centered Gaussians with covariance eigenvalues
$$
 d_k=[(k-\tfrac12)^2\pi^2+2\lambda/3]^{-1}.
$$
Let $Q=\int B B^T$ and $Q_0=Q-I\operatorname{Tr}(Q)/3$. Pointwise $h\le \exp(\lambda S/3+\lambda\|Q_0\|_F/2)$. The mean of $Q$ under the tilt is scalar, and the tilted mean of $\|Q_0\|_F^2$ is at most $12\sum_k d_k^2=O(\lambda^{-3/2})$ for $\lambda\ge1$ (three diagonal variances with factor two and six off-diagonal ones, followed by integral comparison). Consequently
$$
 \Phi/L\ge E_{\rm tilt}\exp(-\lambda\|Q_0\|_F/2)
 \ge\exp[-O(\lambda^{1/4})].
$$
This proves the rate, with no interchange of a large-$\lambda$ and a large-$m$ limit.
