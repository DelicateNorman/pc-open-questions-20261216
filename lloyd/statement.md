# Does the sharp one-site lower bound for Cauchy Anderson moments hold on all finite transitive graphs?

### Field

Mathematical physics — random Schrödinger operators, localization and supersymmetric sigma models

### Statement

Prove or disprove Christophe Sabot's Conjecture 2 [1, §§4–5]. The comparison is between the Lloyd model and the pinned $H^{2|2}$ field. We use dimensionless variables and remove the common positive normalization from the moments.

Take a nonempty finite connected vertex-transitive simple undirected graph on $n$ vertices, with combinatorial Laplacian $L$ (degree minus adjacency) and root $o$. Choose $a,t>0$, $d\in\mathbb R$ and $0<p\le1/2$. Set
$$
 H=aL+dI,\quad R_t=(H+i(1+t)I)^{-1},\quad
 b_t=\sum_j |(R_t)_{oj}|^2,\quad
 q_j(t)=|(R_t)_{oj}|^2/b_t,\quad
 W_{ij}=2t^2 |(R_t)_{ij}|^2 .
$$
Here $b_t>0$ does not depend on the root. With independent $V_j$ of density $1/(\pi(1+v^2))$ on the real line, define
$$
 G_A=(H+t\operatorname{diag}V+iI)^{-1},\qquad
 A=\mathbb E\left[\left(\frac{-\Im (G_A)_{oo}}{b_t}\right)^p\right].
$$

For $r>0$ set $\alpha=2rt b_t\mathbf1$, with $\mathbf1$ the all-ones vector. Draw a real symmetric matrix $M$ with off-diagonal entries $-rW_{ij}$ and random diagonal $s\in\mathbb R^n$. Its probability density in $ds$ is zero unless $M$ is positive definite, and otherwise is
$$
 \frac{\exp\left(-\mathbf1^TM\mathbf1/2-\alpha^TM^{-1}\alpha/2+\mathbf1^T\alpha\right)}
 {(2\pi)^{n/2}\sqrt{\det M}} .
$$
Define
$$
 \psi=M^{-1}\alpha,\qquad
 S_r=\mathbb E\left[\left(1+t\sum_j q_j(t)\psi_j\right)^p\right].
$$
Retain the term $j=o$. The diagonal conductances are absorbed into the integration variables for the law, not dropped from the observable.

Let $\chi(v)=2/(1+\sqrt{1+v})$. Let $U,T$ have respective densities
$$
 \frac{\sin(\pi p)}{\pi}\frac{u^{-p}}{1+u},\qquad
 \frac{s^{-p}e^{-s}}{\Gamma(1-p)}
$$
on the positive half-line. Use the unique $r_*=r_*(p)\in(0,1)$ satisfying
$$
 \mathbb E\chi(T/r_*)=\mathbb E\chi(U)
 =2-\frac{2\Gamma(p+1/2)}{\sqrt{\pi}\Gamma(p+1)} .
$$
**Is it always true that $S_{r_*}\le A$?** The constant must work simultaneously for every graph and all $a,d,t$ at the given $p$.

To translate [1, (4.1)–(4.5), (5.1), (5.5)], take $t=1/\epsilon$, $a=\sqrt{2}\,t/\lambda$ and $d=-aE$. Both original moments are divided by $(2t b_t)^p$. We use the positive spectral density sign as in (5.3): the inverse with positive imaginary shift has negative imaginary diagonal. For the field law we use actual matrix diagonals $s_j=2\beta_j-rW_{jj}$ in the convention of [2, (2.1)–(2.2)]. The pin is uniform throughout.

### Best known result

Sabot [1, November 2026, Proposition 5] proves the strict one-site comparison and shows that no larger lower-bound constant works uniformly even there. His earlier variant allowing arbitrary frozen vertices had a counterexample [1, §4 and AI declaration]. The public formalization [3] lists the one-site step as proved and the multi-site lower comparison as open. We found no general resolution as of 17 December 2026 UTC.

Our attached partial results for review give $S_{r_*}<A<S_1$ for each fixed graph and $p$ when $t$ is sufficiently small, uniformly for $H$ in a fixed compact set. This includes fixed $E,\lambda$ and sufficiently strong pinning. Separately, on the graph of two vertices at $t=1$, $p=1/2$, $d=-a$, we obtain $A-S_{r_*}>1/100$ throughout $3/2\le a\le3$. Neither argument covers arbitrary parameters.

### Why it matters

This would bound a fractional moment of the local spectral density from below using a positive random field. Sabot [1, §4.1] outlines how a comparison uniform in volume and pinning could transfer a delocalization estimate to the Cauchy Anderson model in dimension at least three.

### How an answer can be checked

A proof must control the stated fractional moments on every admissible graph, including arbitrarily weak positive pinning. A disproof can specify one graph, root and parameter choice with rigorous separated bounds $S_{r_*}>A$. A program could check graph automorphisms, bracket the calibrated root and verify integration bounds including tails and rounding. The attached checkers certify a positive gap in the conjectured direction only on the indicated dimer band. The general inequality needs proof review; simulation alone cannot decide it.

### Sources

1. C. Sabot, [The H^{2|2}-model and the Anderson model with Cauchy potential: similarities and a conjectured relation](https://arxiv.org/pdf/2611.27863v1), 20 November 2026, §§2.1, 4 and 5, especially Conjecture 2, Proposition 5 and Lemma 4.
2. C. Sabot and X. Zeng, [Hitting times of interacting drifted Brownian motions and the vertex reinforced jump process](https://arxiv.org/pdf/1704.05394v2), 9 May 2018 version, §2.1, Lemmas A and C.
3. Left to Solve, [public problem and status](https://lefttosolve.com/p/arxiv-2611.27863), [reduction R1, hypothesis H2](https://github.com/lefttosolve2/open-math-agents/blob/22281bad9b2181e266640786ae40349587986c44/reductions/arxiv-2611.27863.R1.lean#L63), accessed 17 December 2026. The parent problem also includes a separate upper comparison.
