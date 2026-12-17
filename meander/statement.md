# Are opposite green crossings negatively correlated in open meandric percolation?

### Field

Statistical physics — critical percolation on random planar maps

### Statement

Resolve David J. Wei's Conjecture 1 [1, §3]. Here is the finite walk formulation of the box in [1, §§2–3, Table 1; 3]. Take any integer $n\ge1$ and $m=2n-1$. Let $U,V$ be independent simple random walks from zero on times $0,\ldots,m$, with independent fair signs as increments. Measure heights away from the horizontal axis in each half-plane.

The green vertices are $0,2,\ldots,2n-2$. For either walk $W$, join green vertices $i<j$ by an undirected edge when
$$
 W_i=W_j,\qquad W_h>W_i\quad(i<h<j).
$$
Use the union of the two edge sets on the same vertices. Let $L(W)$ consist of green indices $i$ with $W_i<W_h$ for every earlier time $h$, and $R(W)$ those with $W_i<W_h$ for every later time $h$. Test against **all** times, including odd ones. Thus $0\in L(W)$.

Let $A$ mean that a component meets both $L(U)$ and $R(V)$, and $B$ that a component meets both $L(V)$ and $R(U)$. The same vertex may serve as both contacts. These events represent the two diagonal green crossings. Reversing and recentering both walks covers the other parity of the left wall.

**Prove or refute**
$$
 p_n=\Pr(A\cap B)\le1/4\qquad\text{for every }n\ge1.
$$

### Best known result

Each diagonal has probability $1/2$ by planar duality and symmetry [1, Eq. (2.2); 2, §2.4]. Wei [1, 9 September 2026] reports exact joint counts through $n=6$ and simulations at larger sizes. His stronger Conjecture 2 predicts monotone decay to zero. Only the uniform quarter bound is asked here.

We submit for review a proof through $n=736$. Mark times at which $U$ is at a weak prefix minimum and $V$ is at a weak suffix minimum. Having marks of both parities forces $A$ without $B$. The probability of this certificate is at least $1/4$ through size 736, but is already below $1/4$ at 737 and ultimately goes to zero. This leaves the general question open in our analysis. We also get negative correlation conditional on the two internal green partitions, but the product of conditional marginals averages to more than $1/4$ already at $n=2$.

### Why it matters

Crossings of the same color in independent bond percolation are positively associated. In this model the random map and the cluster boundaries determine one another [1, 2]. A uniform inequality in the other direction would identify a concrete limitation of applying ordinary percolation intuition to this random geometry.

### How an answer can be checked

A counterexample can give $n$ and an exact count above $2^{4n-4}$ out of $2^{4n-2}$ sign pairs, with a reproducible computation. The materials give two exact transfer algorithms that agree through $n=10$, and a separate verifier for the finite bound via marks. For a proof, control all sizes, including the effect of mixing if conditioning is used. Numerical trends or checking finitely many sizes alone are insufficient.

### Sources

1. D. J. Wei, [Uniform meandric systems as percolation on planar maps: conjectures and a numerical study](https://arxiv.org/pdf/2610.03730v1), 9 September 2026, §§2–3, Conjectures 1–2, Tables 1–2 and Appendix A.
2. J. Borga, E. Gwynne and M. Park, [On the geometry of uniform meandric systems](https://arxiv.org/pdf/2212.00534v2), §§2.1–2.5, especially Proposition 2.1 and Questions 2.2–2.3 for the infinite model.
3. Wei's [simulation code](https://github.com/davidw289/Meandric-System-Numerical-Analysis/blob/c0be53a26f4582e6498ec2d3a1f7011554927993/exponents_corrected.cpp), especially boundary_connections, get_neighbors and check_path. See also the [public finite formulation](https://github.com/Okidoki9903/unsolved-science/issues/4533).
4. C. M. Fortuin, P. W. Kasteleyn and J. Ginibre, [Correlation inequalities on some partially ordered sets](https://doi.org/10.1007/BF01651330), Communications in Mathematical Physics 22 (1971), 89–103.
