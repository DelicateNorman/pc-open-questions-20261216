# Is the square of the unbiased Casati–Prosen triangle map ergodic for every irrational kick?

### Field

Statistical mechanics and nonlinear dynamics — transport and ergodicity in a discontinuous area-preserving system

### Statement

On the unit torus $(\mathbb R/\mathbb Z)^2$ with Lebesgue probability measure $\mu$, take

$$
 \theta(q)=
 \begin{cases}
 +1,&0\le q<1/2,\\
 -1,&1/2\le q<1.
 \end{cases}
$$

For a fixed irrational $\alpha\in(0,1)$ iterate the momentum kick followed by a shear, with **zero bias**:

$$
 p'=p+\alpha\theta(q)\pmod 1,\qquad
 q'=q+p'\pmod 1,\qquad T_\alpha(q,p)=(q',p').
$$

Prove or disprove the ergodicity assertion in Degli Esposti [1, Conjecture 2]: **for every such $\alpha$, is $T_\alpha^2$ ergodic?** In other words, if a measurable set $E$ satisfies $\mu(E\triangle T_\alpha^{-2}E)=0$, must $\mu(E)\in\{0,1\}$?

Equivalently the only $L^2(\mu)$ functions fixed by the squared Koopman operator are constants. With $Uf=f\circ T_\alpha$, an invariant of $U^2$ splits into the two parts $(f+Uf)/2$ and $(f-Uf)/2$. Thus ergodicity of the single step by itself would leave the possible eigenvalue $-1$ to address.

### Best known result

Degli Esposti [1, October 2026] excludes nonconstant $H^1$ eigenfunctions for irrational $\alpha$ and gives numerical evidence concerning the alternating sum and the spectral weight at frequency $\pi$. This does not rule out arbitrary measurable obstructions. The rational case has momentum eigenfunctions [2, Lemma 5], and the zero-bias map can have periodic points even for irrational kicks. We found no general proof or counterexample as of 16 December 2026.

Our notes give necessary roughness estimates for a counterexample. In particular any nontrivial invariant set would satisfy $\mu(E\triangle(E+(0,t)))\ge c_E|t|^{4/5}$ for some $c_E>0$ and all sufficiently small nonzero $t$. A second estimate excludes nonconstant invariant functions with momentum Sobolev regularity of any order above $1/2$, even without assuming position regularity. The unrestricted question remains.

### Why it matters

The map models transport with zero Lyapunov exponent [1–2]. For the symbolic walk $S_n=\sum_{j=0}^{n-1}\theta(q_j)$, a measurable transfer $\theta=g-g\circ T_\alpha$ would make $e^{i\pi g}$ flip sign at each step, obstructing ergodicity of the square [1, Corollary 1]. This connects the question to whether the slowly spreading momentum fluctuations can be represented by endpoint differences.

### How an answer can be checked

A proof must control all measurable invariant sets for every irrational parameter, including exceptionally well approximable ones. A counterexample could specify one proven irrational kick and a nonconstant square-integrable invariant, checking the equation almost everywhere. Isolated periodic points, finite grids, rational approximants and slow numerical decorrelation cannot decide this. The programs check finite strip geometry; the infinite-time step requires a proof.

### Sources

1. M. Degli Esposti, [Random-walk scaling without Bernoulli statistics: transport, persistence and resonances in the triangle map](https://arxiv.org/pdf/2610.34179v2), 29 October 2026, Eq. (1), §3.1, §5.2 and §8, Conjecture 2.
2. M. Horvat, M. Degli Esposti, S. Isola, T. Prosen and L. Bunimovich, [On ergodic and mixing properties of the triangle map](https://arxiv.org/pdf/0802.4211v2), 22 December 2008, §2.4 and Lemma 5.
