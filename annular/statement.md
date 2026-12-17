# Must a rotating annular gravity wave stay above its first bifurcation parameter?

### Field

Fluid dynamics — gravity waves, rotating flows and free boundaries

### Statement

Prove or disprove Quan Wang's global supercriticality conjecture [1, Conjecture 9.1] for the primary branch. Fix
$$
 0<\gamma<1,\qquad R_0=e^\gamma,\qquad
 \sinh^2\gamma<c_0<R_0^2,\qquad p_0=-\gamma R_0\sqrt{c_0}.
$$
In the plane, with polar coordinates $(R,\theta)$, seek even $2\pi$-periodic waves with $1<R<S(\theta)$ occupied by fluid. The relative stream function $\Psi$ is harmonic there, equals 1 at $R=1$, and satisfies on $R=S(\theta)$
$$
 \Psi=0,\qquad p_0^2|\nabla\Psi|^2=Q_\alpha(S),\qquad
 Q_\alpha(R)=R^2-2\alpha R+c_0-R_0^2+2\alpha R_0 .
$$
Use the Euclidean gradient and the regular regime $\Psi_R<0$. The circular solution $S=R_0$, $\Psi=1-\log R/\gamma$ exists for every $\alpha$. Its first angular mode bifurcates at $\alpha_c=R_0+c_0/\sinh\gamma$.

Here is the component convention [1, §§5–6; 2, §2.4]. Use $q=\theta,\ p=-\Psi,\ R=1+h(q,p)$, with even $2\pi$-periodic $h$ of class $C^{3,\beta}$ on the closed strip $-1\le p\le0$, vanishing at $p=-1$, for fixed $0<\beta<1$. Use the product topology in $(\alpha,h)$ with this Hölder norm. Take $\alpha>(R_0-c_0/R_0)/2$ and impose
$$
 (1+h)h_p>\delta\quad\text{on the closed strip},\qquad
 S Q_\alpha(S)>\delta\quad\text{on top}.
$$
Take any $0<\delta<\min\{\gamma,R_0c_0\}$ so the starting circle is interior to both constraints. In this open set take the closure of the noncircular solutions, then its connected component containing the first bifurcation point. Keep the half with $h_q<0$ for $0<q<\pi,\ -1<p\le0$, together with the starting point. This is the crest-at-zero orientation.

**Is $\alpha>\alpha_c$ at every noncircular member of this half, for every such choice of parameters and cutoff?** A fold in $\alpha$ need not violate the inequality.

### Best known result

Wang [1, November 2026, Theorems 6.2 and 7.29, §§8–9] proves local supercriticality and crossing of the laminar radius, and reports numerical support on 23 branches. In the region with two distinct Bernoulli roots and the surface below both, the proved floor is
$$
 \alpha>\alpha_\circ,\qquad \alpha_\circ=R_0+\frac{c_0}{R_0}(1+1/\gamma)<\alpha_c .
$$
Mao and Wang [3, Theorems 3.8 and 4.19] obtain a local sign result over a larger depth range and the weaker global floor $\alpha_\circ$ on their unforced irrotational curve ($\kappa=0$, $r=c_0/R_0^2$). We found no global proof or counterexample as of 17 December 2026 UTC.

Our attached partial result for review: a failure implies a noncircular wave at exactly $\alpha_c$. At any such return, let $T(\phi)$ be the log surface radius in the outer angle of a conformally equivalent circular annulus with the crest at zero [1, Lemma 7.1]. With uniform angular averages, $\gamma-\min T<0.083$, the standard deviation of $T$ is below $0.045$, and $|2\langle T\cos\phi\rangle|<0.060$. These restrictions leave a possible return unresolved.

### Why it matters

Since $\alpha_c>R_0+\sqrt{c_0}$, a positive answer keeps the two stagnation radii apart. This would supply the missing parameter bound for an extreme wave with a $120^\circ$ crest in the remaining band $\sinh^2\gamma<c_0\le(\gamma R_0/(1+\gamma))^2$ [1, Theorem 7.21 and §9].

### How an answer can be checked

A proof can exclude a nontrivial return to $\alpha_c$ by estimates valid throughout this component, using local supercriticality and connectedness. A counterexample needs an actual solution with $\alpha\le\alpha_c$, including a proof of component membership. For a computer-assisted construction, certify the PDE, boundary conditions, inequalities and connected continuation, controlling all omitted modes. Small residuals or a solution on a different branch do not suffice. The analytic steps need expert review.

### Sources

1. Q. Wang, [Stokes corners and the global structure of steady rotating waves in annular domains](https://arxiv.org/pdf/2611.31808v1), 24 November 2026, especially Conjecture 9.1 and Remark 9.2.
2. L. Li and Q. Wang, [Global bifurcation of traveling wave solutions of water-wave equations in curved annular domains](https://doi.org/10.1007/s00208-026-03586-3), 2026; [preprint](https://arxiv.org/pdf/2509.15881v1), (2.29) and Theorem 2.2.
3. Y. Mao and Q. Wang, [Tidally forced traveling waves in a curved annular domain: direct estimates, global continuation and imperfect bifurcation](https://arxiv.org/pdf/2611.35516v1), 26 November 2026, §§2–4.
