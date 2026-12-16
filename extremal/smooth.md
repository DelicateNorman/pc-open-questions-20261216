# Two tests for the missing infinite-order step

These reductions concern the [question](statement.md), with **one fixed coupling**. They are not existence or nonexistence proofs. Use the [jet equations](jets.md), with $m=0$.

## Uniform control, not just feasibility at each order

Existence of the required smooth trace is equivalent to the following compactness condition. There is a sequence of smooth traces meeting the order-$k$ conditions, $k\to\infty$, in the specified affine gauge, with

* common positive lower bounds for $r,D$ on the interval and for $p(0)$;
* a common bound on each $C^j([0,1])$ norm of the traces (the bound may depend on $j$).

A single smooth solution gives a constant sequence. Conversely, diagonal compactness gives a subsequence converging in every fixed $C^j$. Solve for $r$ from the prescribed final values; continuous dependence for the linear ODE gives convergence of all its derivatives, then likewise for $Q,D$. The lower bounds avoid the singular denominators. For each fixed order the finite transport is continuous along this subsequence by induction through the linear equations. Every fixed condition therefore passes to the same limit. The [construction here](jets.md) violates even the first derivative bound.

## Analyticity in the transverse direction

One can replace the infinitely many transverse scalar conditions by the vanishing of one function on a short interval. This uses analyticity **in $U$ only**, not analyticity of the prescribed smooth trace in $V$.

Choose exactly flat incoming data at $V=0$, with slope $a=-1/(4p(0))$. They have the prescribed initial corner jets. Consider $r,L,\operatorname{Re}\Phi,\operatorname{Im}\Phi$ as an element of the real Banach algebra $C^1([0,1]_V)^4$ in the open set $r>0$. In the following formulas take all integrals from $0$ to $V$ on the current slice, and recover $Q,A$ by integrating their $V$ equations with zero initial values.

Compute successively, with $E=e^L$ (the exponential) and $e$ otherwise denoting the coupling,
$$
\begin{aligned}
\nu&=\Big(a r(U,0)+\tfrac14\int E(-1+Q^2/r^2)\Big)/r,\\
B&=-\Big(\int[\nu\Phi_V+i e E Q\Phi/(4r)]\Big)/r,\\
\partial_U(r,\Phi,L)&=\Big(\nu,\ B-i e A\Phi,\ \int[2\nu r_V/r^2+E(1-2Q^2/r^2)/(2r^2)-2\operatorname{Re}(B\overline{\Phi_V})]\Big).
\end{aligned}
$$
The first two identities integrate $\partial_V(rr_U)$ and $\partial_V(rB)$. At the corner these rules preserve the flat incoming data: $r_U=a$, $\partial_U L=0$ and $\partial_U\Phi=0$ there. On the trace at $U=0$ start with $L=0$.

The right side maps the open set real-analytically into the same space: first derivatives in $V$ occur under integrals, and integration is bounded from $C^0$ to $C^1$. Evaluation at $V=0$ is bounded. Reciprocals have convergent local Neumann series; complex conjugation here is just reflection of one real component. Complexify the real components separately. On a sufficiently small ball the extension is holomorphic with bounded norm and derivative, so the integral Picard map on a sufficiently small closed complex $U$ disk preserves that ball of continuous, interior-holomorphic functions and is contractive. Its fixed point is analytic in the interior.

Its derivatives at $U=0$ reproduce the prescribed transport recursively, since differentiation commutes with the bounded integration operators and Maxwell compatibility fixes the same charge derivatives. Evaluating at $V=1$ is continuous. Therefore vanishing of $\partial_U^j\Phi(0,1)$ for **all** $j\ge0$ is equivalent to $\Phi(U,1)=0$ on some open interval of real $U$ about zero for this auxiliary evolution. The choice of flat incoming extension is part of this test; an arbitrary smooth extension with the same jets need not be analytic.
