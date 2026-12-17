# Strict improvement at the lower end

We use the rational data of Abu-Ajamieh and Huo [1, §§3 and 5], not their executable code. The archive location and exact member digest are in the [replay guide](README.md). Our contribution here is a rational adjustment to their matrices. We do not reproduce their data in this directory.

Use the notation of [periodic.md](periodic.md), now with $s=\nabla u$, $A=\nabla^2u$, $r=s^\top s$, $q=\operatorname{tr}A^2$, $h=\operatorname{tr} A$ and $d=\|\nabla^3u\|^2-2\operatorname{tr}(A^3)$. The scalar $\tau>0$ is an optimization parameter, not heat time. Set
$$
 H=(r+\tau)^2+q+\tfrac14(r+\tau)h+\tfrac32 s^\top A s .
$$
Writing $s=(x,y)$ and $A$ with entries $A_{11}=l$, $A_{12}=m$, $A_{22}=n$, this is
$$
 \tfrac12(l-n+\tfrac34(x^2-y^2))^2+2(m+\tfrac34xy)^2+
 \tfrac12(h+r+\tfrac14\tau)^2+
 \tfrac7{32}r^2+\tfrac74 r\tau+\tfrac{31}{32}\tau^2.
$$
In particular there is no zero of the denominator.

## The verified identity

The downloaded data specify a field $J$ and eleven lists of two-component polynomial features $v_{ki}$ with symmetric rational matrices $M_k$ and weights $\tau^{p_k}$ ($p_k=0$ or $1$). Define
$$
 G(M)=\sum_{k,i,j}\tau^{p_k} M_{k,ij}\,v_{ki}\cdot v_{kj}.
$$
For $c_0=231691/250000$ the original identity checked by [lower.py](lower.py) is
$$
 H^3(d-2c_0\tau q+c_0\tau^2 r)
 =G(M)+H(\nabla\cdot J+s^\top J)-2J^\top \nabla H .
$$
The computation treats the fourteen spatial derivatives of $u$ of orders one to four and $\tau$ as independent indeterminates. Spatial differentiation uses the chain rule on the first nine jet variables, holding $\tau$ fixed. After division by $H^3$ and multiplication by the density $f$, the last two terms together are exactly $\operatorname{div}(fJ/H^2)$. We can integrate on the torus, where the boundary terms cancel, and use the plane-to-torus transfer. Alternatively on the plane, the moment bounds in [periodic.md](periodic.md) and the lower bound for $H$ allow the cutoff argument of [1, §3.5].

Let $\delta=10^{-7}$ and $\alpha=412118595365659/10^{15}$. The [adjustments](adjustments.json) are triples of zero-based indices (block, row, column) with a rational coefficient giving one triangle of a symmetric matrix $T$; unspecified entries vanish. Our second checked identity is
$$
 G(T)=\delta H^3((1-2\alpha)\tau^2r+2\alpha\tau q).
$$
Both $M$ and $M-T$ have positive definite blocks. Thus replacing $M$ by $M-T$ gives after integration
$$
 D-2a\tau Q+b\tau^2 I\ge0,\quad
 a=c_0+\alpha\delta,\quad b=c_0-(1-2\alpha)\delta.
$$
In particular $a,b>0$ and $\tau=aQ/(bI)$ gives
$$
 c_*\ge a^2/b=2a-b+(a-b)^2/b>0.9267641 .
$$
The direction of subtraction matters. A sufficiently large multiple of the same adjustment still satisfies its scaled polynomial identity but fails positivity.

## How we obtained and tested the adjustment

Keep the denominator and divergence field fixed. Use only entries coupling features free of third derivatives. We searched for a response on the axis $y=0$ in the gradient variables. The scalar linear system there had 3,583 candidate entries and numerical rank 238. Restricting the axis and features is only a search heuristic.

In each block, take the Schur complement of the frozen coordinates and use its Cholesky factor $L$. With $T=LYL^\top$ on the active coordinates, the target is to keep the largest eigenvalue of each $Y$ below one. Alternately reducing the spectral excess and projecting the changes onto the linear nullspace gave a direction with a small margin. We rounded the response, then used rational linear algebra on selected pivot columns to cancel the residual. No numerical rank, symmetry reduction or tolerance enters the final proof.

[lower.py](lower.py) checks all monomials including those off the axis, and checks positivity by symmetric fraction-free elimination without row exchanges and with positive diagonal factors. [audit.py](audit.py) separately checks the coefficients of $\det(xI+M_k)$ and the corresponding adjusted polynomials after positive denominator clearing. Strict positivity of all coefficients excludes every nonpositive eigenvalue by symmetry. It also uses directional derivatives on individual test jets; those spot checks alone would not establish the polynomial identity.

[1] is [the prior lower-bound paper](https://arxiv.org/pdf/2610.20653v1).
