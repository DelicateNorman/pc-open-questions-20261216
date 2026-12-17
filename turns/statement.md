# Does a least-cost path formula determine the spectrum of an open chain with a circular complex potential?

### Field

Mathematical physics — non-Hermitian lattice Hamiltonians and semiclassical spectral asymptotics

### Statement

Settle the limiting eigenvalue prediction of Boris Shapiro [1, Conjecture 10.17] for every proper circular arc with hopping at most one quarter of its radius, including arcs with two crossings. We state the potential formula using only real integrals.

Fix $0<\alpha\le1/4$, $\varphi\in\mathbb R$ and $0<\theta<2\pi$. Write $V(x)=e^{i(\varphi+\theta x)}$. For $N\ge1$ let
$$
 (H_N u)_j=\alpha(u_{j-1}+u_{j+1})+V(j/N)u_j,
 \quad 0\le j<N,\qquad u_{-1}=u_N=0 .
$$
Let $\mu_N$ assign mass $1/N$ to each eigenvalue, counting algebraic multiplicity.

For a complex energy $E$, consider the horizontal segment traced by
$$
 w(p)=E-2\alpha\cos p,\qquad 0\le p\le\pi.
$$
For the prediction ignore the real energy axis, heights $\Im E=\pm1,\Im V(0),\Im V(1)$ and energies with $|E\pm2\alpha|=1$. These exclusions have zero planar area. List in order of **position** the $x_j\in(0,1)$ for which $V(x_j)$ lies on this segment. There are $m\le2$ of them, each with a unique $p_j$ such that $w(p_j)=V(x_j)$. Put $x_0=0$, $x_{m+1}=1$ and
$$
 A_j=\int_{x_j}^{x_{j+1}}
 \operatorname{arcosh}\left(\frac{|E-V(x)+2\alpha|+|E-V(x)-2\alpha|}{4\alpha}\right)\,dx .
$$

If $m=0$, set $C(E)=0$. Otherwise minimize the following cost over words of length $m+1$ in D and R, one letter per interval, with no consecutive R's.

Each R at index $j$ costs $A_j$. At a crossing $x_j$ with adjacent letters DD, choose an end $b=0$ or $\pi$ such that $|w(p)|\ne1$ strictly between $p_j$ and $b$. Pay

$$
 U_{j,b}=\frac1\theta\int_{\min(p_j,b)}^{\max(p_j,b)} \left|\log|w(p)|\right|\,dp.
$$

If neither end is allowed, the word cannot be used. Check the **whole circle** for intervening intersections, even those outside the sampled arc. DR and RD have no extra cost. The alternating words are always possible.

With $C(E)$ the resulting minimum, set
$$
 F(E)=\log\alpha+\sum_{j=0}^m A_j-2 C(E).
$$

**Prove or disprove** that for every such fixed choice of parameters, $\mu_N$ converges weakly to a probability measure $\mu$ whose logarithmic potential satisfies
$$
 \int_{\mathbb C}\log|E-z|\,d\mu(z)=F(E)
 \quad\text{for planar almost every }E .
$$
This specifies the measure uniquely by the distributional Laplacian. There is no pointwise assertion at eigenvalues.

### Best known result

Shapiro [1, v2, 25 November 2026] proves the formula under a switching estimate and absence of persistent ties (Theorem 10.6), establishes the estimate under a geometric condition (Theorem 10.10), and treats $V(x)=-i e^{3\pi i x/2}$ subject to the tie hypothesis (Theorem 10.15 and Corollary 10.16). Section 11 notes the tie question even there. The nonconvergent example of Theorem 1.3(5) has different hopping and splits into blocks. We found no general resolution for the family above as of 17 December 2026 UTC.

Our attached partial result for review excludes identically equal costs of different histories on open sets for every proper arc. We express the phase derivatives by boundary values of a rational function and recover a sign lost by exponentiation. This removes the tie hypothesis in the cited special case if the switching results of [1] are used. Other arcs can have two crossings that cannot be connected by a common inverse of the potential along the energy segment, so the cited geometric criterion does not cover them.

### Why it matters

For this open chain the local dispersion sweeps a two-dimensional region while the actual eigenvalues can accumulate on curves. Traces of powers alone need not distinguish the two distributions. The proposed formula would quantify how changing between locally growing and decaying solutions redistributes spectral weight [1, §§1 and 10].

### How an answer can be checked

One sufficient route is a proof of the switching estimate (Sw) of [1, §10.5] almost everywhere, together with the non-resonance argument. Another is local $L^1$ convergence of $N^{-1}\log|\det(EI-H_N)|$ to $F$. A counterexample must demonstrate failure of weak convergence or incompatibility with the proposed potential on more than a null set, for fixed parameters. The attached checker encloses the winning costs and compares finite Dirichlet determinants at three energies. These finite checks do not establish the asymptotics, which require proof review.

### Sources

1. B. Shapiro, [The enigma of locally Toeplitz matrices. I. Discrete Schrödinger operators with complex potential](https://arxiv.org/pdf/2611.09301v2), 25 November 2026 version, §§1, 3, 4, 10 and 11, especially Definitions 10.1 and 10.3, Lemma 10.5, Conjecture 10.17 and the paragraph immediately before it.
