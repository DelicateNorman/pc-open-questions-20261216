# Must symmetric prograde cycler families in the restricted three-body problem begin at a saddle-center?

### Field

Celestial mechanics — periodic orbits and Hamiltonian bifurcations

### Statement

Ross and Roberts-Tsoukkas [1, p. L052201-4] conjecture a universal birth mechanism for orbits that alternately circle two primaries. Consider the following precise version with one visit to each side per period.

In the rotating planar circular restricted three-body problem take $0<\mu\le 1/2$, with masses $1-\mu,\mu$ at $x=-\mu,1-\mu$ on the horizontal axis, distances $r_1,r_2$, and
$$
\Omega=(x^2+y^2)/2+(1-\mu)/r_1+\mu/r_2,\qquad
\ddot x-2\dot y=\Omega_x,\quad\ddot y+2\dot x=\Omega_y .
$$
Write $C=2\Omega-\dot x^2-\dot y^2$. Let $x_3<-\mu<l<1-\mu<x_2$ be the three roots of $\Omega_x(x,0)=0$, i.e. the abscissae of $L_3,L_1,L_2$, respectively. Require the strict Jacobi window

$$
C_{\min}(\mu):=\min_{s\in\mathbb R}2\Omega(l,s)<C<2\Omega(l,0).
$$

At $\mu=1/2$ the lower endpoint is $11/4$, attained at $L_4,L_5$. Below that endpoint the whole line $x=l$ would be accessible, so the passage test alone would not distinguish the inner neck.

For fixed positive integers $(k_1,k_2)$ consider collision-free periodic orbits of **least** period $P$ satisfying:

* Per period, $x=l$ is met transversely exactly twice, once each way, through the inner passage: at a crossing height $y$ require $2\Omega(l,s)>C$ for every $s$ between $0$ and $y$.
* Use this explicit interior-realm convention: $x_3<x(t)<x_2$ for **all** $t$, with the two sides of $x=l$ corresponding to the two primary realms. This does not require the outer necks to be energetically closed. All meetings with $y=0$ are transverse. In the outer sections of [1, Eq. (3); 2, Def. 1], require exactly $k_1$ hits with $x<-\mu,\ \dot y<0$ and $k_2$ with $x>1-\mu,\ \dot y>0$ per period. **No retrograde outer hits** are allowed: neither $x<-\mu,\ \dot y>0$ nor $x>1-\mu,\ \dot y<0$ on $y=0$.
* Choose phase so that $y=\dot x=0$ at $0$ and $P/2$, with $x(0)<l<x(P/2)$. These are the two symmetry hits; they need not be adjacent axis crossings.

A family means a non-singleton connected component of these solutions in $(x(0),\dot y(0),P)$ at fixed $\mu,k_1,k_2$. The strict Jacobi window, confinement and component conventions specify our restricted question; they are not asserted to be equivalent to every use of “cycler”.

**Must every such family attain its supremum of $C$ at a nondegenerate saddle-center of the planar return map?** That is, somewhere on it at $C_*=\sup C$, the derivative of the local fixed-energy return near time $P$ is a nonidentity matrix with both multipliers $+1$, and after eliminating one variable its fixed-point equation $g(q,C)=0$ satisfies
$$
g=g_q=0,\qquad g_{qq}g_C>0 .
$$
Locally the two orbits on the $C<C_*$ side are elliptic and hyperbolic, respectively. The question does not require vertical stability or uniqueness of the maximizing orbit.

### Best known result

Ross and Roberts-Tsoukkas [1, November 2026] report this bifurcation in every family they computed, with stable examples from $\mu=0.001$ to $1/2$ (Table I, Fig. 3). They give a construction with invariant manifolds and a generic bifurcation argument, leaving universality conjectural. We found no general proof or counterexample as of 16 December 2026.

For review, the accompanying interval calculation proves a **local** saddle-center for $(1,1)$ at equal masses near $C=3.634060155175$. Its vertical index lies between $-0.954$ and $-0.953$. The proof extends this local birth and a linearly stable side to all mass ratios sufficiently close to equality. It does not locate the global maximum on that component.

### Why it matters

An elliptic branch can occupy a tiny range of Jacobi constants [1, pp. L052201-3–4]. A universal birth mechanism would explain where to look for planar stability in the chaotic transport region between the primaries.

### How an answer can be checked

A proof must control the component up to its supremum, ruling out loss of confinement or of the strict Jacobi window, collision, loss of the itinerary, unbounded periods or other limiting mechanisms, and establish the fold there. A counterexample needs one component with no maximizing saddle-center. A validated continuation with rigorous endpoint analysis could suffice. For a local check one can enclose the two section hits, the flight derivatives through second order and the return shear as in the materials. Neither two intersections in a section plot nor a numerical multiplier near $+1$ suffices.

### Sources

1. S. D. Ross and M. Roberts-Tsoukkas, [Stable ballistic prograde cyclers in the three-body problem](https://doi.org/10.1103/6jy8-bls1), Physical Review E **114**, L052201 (30 November 2026), [journal text](https://ross.aoe.vt.edu/papers/ross-roberts-tsoukkas-2026.pdf), Eqs. (1)–(7) and p. L052201-4. Use the journal Table I for the primitive equal-mass period, not the triple period in [arXiv v3](https://arxiv.org/pdf/2606.29189v3).
2. S. D. Ross and M. Roberts-Tsoukkas, [Stable, low-energy prograde Earth-Moon cycler orbits](https://ross.aoe.vt.edu/papers/ross-roberts-tsoukkas-2025-AAS-25-621.pdf), AAS 25-621 (2025), Definition 1 and Eqs. (9)–(11).
