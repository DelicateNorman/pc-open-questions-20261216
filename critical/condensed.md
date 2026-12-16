# Why the fixed supercritical argument does not decide criticality

Here is a separate result for review on the same family of surfaces. It addresses the **exponent** in Remark IV.6 of [Arezzo and Scardicchio, arXiv:2611.02025v1](https://arxiv.org/pdf/2611.02025v1), denoted by AS below. It does not give the prefactor in Remark IV.5 or the answer at energy two.

Fix $\varepsilon>2$. Replace $2N$ by $\varepsilon N$ in the second constraint of the [question](statement.md) and write $\mu,\lambda$ for the resulting probability and gap. Put $a=\sqrt{\varepsilon-2}$ and $b=(\sqrt2-1)a$.

**Claim.** For this fixed $\varepsilon$,
$$
 \lim_{N\to\infty}\frac{-\log\lambda}{\sqrt N}=b .
$$
We take as inputs from AS their upper bound on $\lambda$ (Theorem IV.1), their area bound (Proposition III.8), and their **deep-cap** Poincaré estimate (74). Our contribution is a transport estimate in enlarged maximum cells. Their overlaps are exponentially small but have the right exponent, whereas we can make the additional cost inside a cell arbitrarily small on the logarithmic scale. All intrinsic energies below use the occupation metric.

## 1. The core of one cell

Write $t=q_i$, $n=N-1$, $t_* =1+\sqrt{n(\varepsilon-1)}$, and choose $0<\eta<a$. Set $A=(a-\eta)\sqrt N$. For the full cap $C_i=\{t>A\}$, let $m_i$ be the mean of $f$ over $C_i$. Then
$$
 \int_{C_i}(f-m_i)^2\,d\mu
 \le \exp\{\eta\sqrt N+o(\sqrt N)\}\int_{C_i}|\nabla_M f|^2\,d\mu. \tag{1}
$$

Here are the details of the modification of AS §VI.B. For $t>K>2\varepsilon$ use coordinates
$$
 H=\frac{nt}{N-t},\quad r_j=\frac{n q_j}{N-t}\ (j\ne i),\quad
 \sum r_j=n,\quad S=\sum r_j^2=\varepsilon(n+H)^2/N-H^2.
$$
Then $dS/dH=-2B$, $B=H-\varepsilon(n+H)/N>0$. The chart domain for $t>K$ is the positive simplex intersected with $S<S(K)$, where $S(K)$ is the value at $t=K$. The inverse is $q=N(H,r)/(n+H)$, with the first entry placed at $i$. It has polynomially bounded differential since $dH/dS=-1/(2B)$ and $B$ stays bounded below. AS Lemma VI.1 gives the surface density in this chart, up to an $N$-dependent constant independent of position:
$$
 w=(1+H/n)^{-n}/(t-\varepsilon).
$$
It is decreasing with $t$, and $\log w=-t+O(\log N)$ uniformly since $t\le t_*$ and $H=t+O(1)$.

For (1) use the chart with $K=A$. Take the regular level $T=a\sqrt N+O(N^{1/4})$ specified in AS (8). On $t\ge T$ AS (74) bounds the Poincaré constant by $O_\varepsilon(\sqrt N)$. Call the mean there $m$. Replace $f$ by $g=f-\chi(t)(f-m)$ with $\chi$ zero up to $T$, one above $T+1$, and linear between. Since $|\nabla_M t|\le1$, both $\int_{C_i}(f-g)^2$ and the energy of $g$ are bounded by a polynomial times the energy of $f$ on $C_i$. For $g$ raise the chart weight to $\max(w,w(T+1))$; this can only increase the minimized squared error and does not change its energy since $g$ is constant where the weight changes. The ratio of extreme weights is now $\exp\{\eta\sqrt N+o(\sqrt N)\}$. Apply the unweighted Payne–Weinberger inequality on the convex chart (constant at most squared diameter divided by $\pi^2$), comparing the raised weight by its extrema. The chart diameter and differential cost only polynomial factors. This proves (1).

## 2. An outward field in a larger domain

Fix $0<p<1$ and $1<L<1/p$. Take $K>2\varepsilon$ sufficiently large but **independent of** $N$. Let
$$
 D_i=\{t>K,\ q_j<Lt\ \text{for all }j\ne i\}.
$$
All regions are taken inside the positive relative interior, up to null faces. The additional chart inequalities are $r_j<LH$. The larger root $H(S)$ is decreasing and concave ($H''(S)=-(1-\varepsilon/N)/(4B^3)$), hence $H(|r|^2)$ is concave. The restricted chart is a bounded convex domain with interior, so the divergence theorem with Sobolev traces applies. Here $S=O_\varepsilon(n)$ and $B=H(1-\varepsilon/t)>H/2$.

Use an auxiliary weight
$$
 W=\exp\{-p[(1-\varepsilon/N)H-(\varepsilon n/N)\log H]\},
 \quad \frac{d\log W}{dS}=\beta/2,\quad\beta=p/H.
$$
Since $H=t+O(1)$, the oscillation of $\log(w/W)$ is at most
$$
 (1-p)\sqrt{(\varepsilon-1)N}+O_{\varepsilon,K}(\log N). \tag{2}
$$

Define a tangent vector field on the affine hyperplane $\sum r_j=n$ by
$$
 \phi(x)=\frac{x^2}{1-\beta x},\qquad C=\sum_j\phi(r_j),
 \qquad V_j=\phi(r_j)-r_j C/n .
$$
All denominators are at least $1-pL>0$. Since $\phi(x)/x$ is increasing (extend by zero at zero), $r\cdot V\ge0$ by nonnegative covariance of $x$ and $\phi(x)/x$ under probabilities $r_j/n$. Thus the directional derivative $V(H)=-r\cdot V/B\le0$. On $r_j=0$ we have $V_j=0$; on $t=K$ the derivative of $t$ is nonpositive. On $r_j=LH$ the coordinate is maximal, so $V_j\ge0$ and $V(r_j-LH)\ge0$. Therefore the outward flux is nonnegative on every regular face, the sign needed below.

Write $\phi_j=\phi(r_j)$, primes for derivatives in the argument holding $\beta$ fixed and dots for derivatives in $\beta$. With Euclidean divergence on the affine hyperplane,
$$
 \begin{aligned}
 W^{-1}{\rm div}(WV)
 &= \sum \phi'_j-\frac{n-1}{n}C-\frac1n\sum r_j\phi'_j\\
 &\quad+2\beta'(S)\left(\sum r_j\dot\phi_j-\frac S n\sum\dot\phi_j\right)\\
 &\quad+\beta\left(\sum r_j\phi_j-\frac S n C\right),\qquad
 \beta'(S)=\frac{p}{2BH^2}.
 \end{aligned}
$$
For the first line take the trace of the fixed-parameter derivative after projection by $I-\mathbf1\mathbf1^T/n$. The second is the trace of the rank-one change from the varying parameter; the third is $V\cdot\nabla\log W$.

The key cancellation is $-C+\beta\sum r_j\phi_j=-S$. Also $\phi'_j=2r_j+O_{p,L}(r_j^2/H)$, $\dot\phi_j\le r_j^3/(1-pL)^2$, $C=O_{p,L}(S)$. The positive part of the second line is at most a constant times $\sum r_j^4/H^3=O_{p,L}(S/H)$. Consequently
$$
 W^{-1}{\rm div}(WV)\le 2n-S+O_{p,L}(S/H+S/n). \tag{3}
$$
In particular the upper bound is $O_{\varepsilon,p,L}(n)$ everywhere. When $t\le A$,
$$
 S/n\ge\varepsilon-(a-\eta)^2-o(1)=2+2a\eta-\eta^2-o(1).
$$
Taking $K$ large depending on $\varepsilon,p,L,\eta$, then $N$ sufficiently large, makes (3) at most $-cn$ there for some fixed $c>0$.

Apply integration by parts to $h=f-m_i$ in this chart:
$$
 cn\int_{D_i\setminus C_i}h^2 W
 \le C_0 n\int_{D_i\cap C_i}h^2W+
 2\int_{D_i}h\, V\cdot\nabla_r h\, W .
$$
Indeed the boundary term appears with a minus sign. All chart integrals use affine Euclidean measure. The last term is at most $(cn/2)\int_{D_i}h^2W$ plus a polynomial times $\int_{D_i}|\nabla_M f|^2W$, by the polynomial bounds on $|V|$ and the chart differential. For fixed $N$ the metric and weights are regular on the chart closure; the integration is valid by $H^1$ approximation. Absorb, compare weights by (2), and bound the remaining core integral by the one on the **full** cap in (1). We obtain, with $E(f)=\int|\nabla_M f|^2d\mu$,
$$
 \int_{D_i}|f-m_i|^2\,d\mu
 \le \exp\{[\,\eta+(1-p)\sqrt{\varepsilon-1}\,]\sqrt N+o(\sqrt N)\}\,E(f)
 =:P_N E(f). \tag{4}
$$
This does not assume that the full core cap lies inside the enlarged cell.

## 3. Connecting the cells

Let $B_i$ be the set with strict maximum at $i$. Ties have zero area. On $B_i$, $t>\varepsilon$ since $\sum q_j^2/\sum q_j=\varepsilon$ is a weighted average. To cover the part with $t\le K$, hold the residual direction $\omega$ fixed as in AS Lemma III.2:
$$
 q_{-i}(s)=c(s)\mathbf1+\rho(s)\omega,\qquad
 c(s)=(N-s)/n,\qquad
 \rho(s)^2=N(\varepsilon-1)-N(s-1)^2/n .
$$
As $s$ increases from $t$ to $K+1$, $c/\rho$ increases, preserving positivity. Coordinates with positive $\omega_j$ decrease and those with nonpositive $\omega_j$ stay at most one. Thus site $i$ stays maximal. The metric coefficient of $ds^2$ is $1/\gamma(s)$ with $\gamma(s)=1-1/N-(s-1)^2/[N(\varepsilon-1)]$, and the area density in $(s,\omega)$ is $\rho^{N-3}/\sqrt\gamma$. On $[\varepsilon,K+1]$ the coefficient and all density ratios are bounded by constants depending only on $\varepsilon,K$ (the relative variation of $\rho$ is $O(1/N)$).

Compare the value at $t$ to the values at $s\in(K,K+1)$ by the fundamental theorem on almost every meridian. Cauchy–Schwarz bounds the squared difference by $O_{\varepsilon,K}(1)$ times the integral of $|\nabla_M f|^2$ along that segment in the level variable. Average over $s$, integrate over starting points and use the bounded ratios and bounded intervals; every endpoint is in $D_i$. Thus
$$
 \int_{B_i}|f-m_i|^2d\mu
 \le C_{\varepsilon,K}\left(\int_{D_i}|f-m_i|^2d\mu+E(f)\right).
$$
This uses only interior segments, including at exceptional values $N/\varepsilon\in\mathbb Z$.

For $i\ne j$ restrict both $q_i,q_j$ to $[z,z+1]$ with $z=a\sqrt{N/2}$, and every other coordinate to $[0,z)$. For large $N$ this lies in $D_i\cap D_j$ up to null sets since $L>1$. With $m=N-2$ remaining variables, the two residual totals $s=N-q_i-q_j$ and $v=\varepsilon N-q_i^2-q_j^2$ lie within $O_\varepsilon(\sqrt m)$ of $(m,2m)$. Hence $e^{-s}\Omega_m(s,v)\ge c_\varepsilon/m$ by the exponential local limit in [the density lemma](tilt.md), using the positive Gaussian minimum on a compact region. The cutoff at $z$ costs at most
$$
 m\int_z^\infty e^{-y}\sup_{s',v'} e^{-s'}\Omega_{m-1}(s',v')\,dy
 = O(e^{-z})
$$
in this density by a union bound. Integrate over the unit square and divide by $\Omega_N(N,N\varepsilon)\le\exp\{N-a\sqrt N+O_\varepsilon(\log N)\}$ from AS Proposition III.8. This gives
$$
 \mu(D_i\cap D_j)\ge \exp\{-b\sqrt N-O_\varepsilon(\log N)\}.
$$

Integrating $|m_i-m_j|^2\le2|f-m_i|^2+2|f-m_j|^2$ over this overlap bounds each squared mean difference by $4P_N E(f)$ divided by the overlap mass. Estimate the global variance by the squared error about $m_1$, summing over the $B_i$ and inserting $m_i$ on each. The factors polynomial in $N$ have negligible logarithms on this scale, so
$$
 \limsup_N\frac{-\log\lambda}{\sqrt N}\le
 b+\eta+(1-p)\sqrt{\varepsilon-1}.
$$
First take the size limit with fixed parameters; then let $\eta\downarrow0$ and $p\uparrow1$, choosing $L$ and $K$ anew in each application. AS Theorem IV.1 gives the reverse liminf. This proves the claim using the stated inputs. At $\varepsilon=2$ the required $0<\eta<a$ does not exist and the drift margin $2a\eta-\eta^2$ disappears.
