# Can a Minkowski light cone be glued smoothly to an extremal Reissner–Nordström horizon at every order at once?

### Field

General relativity — characteristic data for charged scalar collapse

### Statement

Consider the characteristic version of the smoothness question in Kehle and Unger [1, Remarks 1.6 and 1.8]. Work in four dimensions, spherical symmetry, zero cosmological constant, with a **massless** complex charged scalar. Use units with final horizon radius, mass and charge all one; $e>0$ denotes the dimensionless coupling (physical coupling times radius).

On the outgoing null segment $U=0,\ 0\le V\le1$, write a prime for $\partial_V$. Seek **one** $\phi\in C^\infty([0,1];\mathbb C)$ with all derivatives, including order zero, vanishing at both ends. Solve
$$
r''=-r|\phi'|^2,\qquad Q'=er^2\operatorname{Im}(\phi\overline{\phi'}),\qquad D'=1-Q^2/r^2 ,
$$
with $r(1)=1,\ r'(1)=0,\ Q(0)=0,\ D(0)=r(0)/r'(0)$. Require $r'(0)>0$, $Q(1)=1$, and $r,D>0$ everywhere. Here $D=-4rr_U$ on the segment.

For clarity the **transverse** conditions are specified by this recursion, equivalent to the double-null equations of [1, §2.1.2]. The metric is $-\exp(L)\,dU\,dV+r^2d\omega^2$ with unit round angular metric; the potential is $A\,dU$. Start with $(r,\Phi,L)=(r,\phi,0)$ at $U=0$. At each formal $U$ order let $\int$ denote integration from $0$ to $V$, put $E=\exp L$, $a=-1/(4r'(0))$ fixed from the starting trace, and use
$$
\begin{aligned}
Q&=e\int r^2\operatorname{Im}(\Phi\overline{\Phi_V}),\qquad A=-\int E Q/(2r^2),\\
r_U&=\left[a r(U,0)+\tfrac14\int E(-1+Q^2/r^2)\right]/r,\\
B&=-\left[\int (r_U\Phi_V+i e E Q\Phi/(4r))\right]/r,\qquad \Phi_U=B-i e A\Phi,\\
L_U&=\int \left[2r_Ur_V/r^2+E(1-2Q^2/r^2)/(2r^2)-2\operatorname{Re}(B\overline{\Phi_V})\right].
\end{aligned}
$$
These formulas fix flat incoming data at $V=0$; $B$ is the gauge covariant derivative. By differentiating successively at $U=0$ they determine every transverse derivative without assuming a convergent formal series.

**Does there exist any finite $e>0$ and one such admissible trace with $\partial_U^j\Phi(0,1)=0$ for every $j\ge1$?** These are horizon sphere matching conditions up to gauge. A different trace for each finite cutoff $j\le k$ does not suffice.

### Best known result

Kehle and Unger [1, JEMS online 2025, Theorem 2B] give gluing for every fixed finite order at sufficiently large coupling, possibly depending on that order. Schneider [2, 2026] proves $e>1/3$ necessary and $e>\sqrt{(3+\sqrt{33})/3}$ sufficient at order zero. Lee [3, 2026, Table 1] reports numerical examples down to $1.083,1.666,2.735,3.353$ at orders 0 through 3; his Note Added mentions an unchecked argument for necessity of $e>1/2$. We found no all-orders result as of 16 December 2026.

For review, our materials give a square identity and a two-stage construction proposing the sharp finite-order condition $e^2-m^2>1/4$ for the null data with dimensionless scalar mass $m$ [3,4], including the massless case here. They use a different profile for each finite order. The estimates do not control a common smooth limit.

### Why it matters

Finite-order gluing is a key step in constructing collapse to exact extremality in finite advanced time [1]. The question asks whether the same matching mechanism works at smooth regularity. It concerns this null construction, not arbitrary collapse or the full conjecture of [5].

### How an answer can be checked

For existence, give one profile or an existence proof with strict admissibility and a simultaneous argument for every transverse condition. A compactness proof could use smooth finite-order traces at fixed coupling with common bounds at each derivative order and uniform margins on $r,D,r'(0)$. A nonexistence proof must exclude all such profiles. The accompanying notes reduce the transverse conditions to vanishing on a short interval for an auxiliary evolution analytic in $U$. A finite residual table cannot settle the question.

### Sources

1. C. Kehle and R. Unger, [Gravitational collapse to extremal black holes and the third law of black hole thermodynamics](https://doi.org/10.4171/JEMS/1591); numbering here follows [arXiv v2](https://arxiv.org/pdf/2211.15742v2), Remarks 1.6, 1.8, §§2–4.
2. B. Schneider, [Scalar charge bounds for extremal black hole formation](https://arxiv.org/pdf/2608.23355v1), Definition 1 and Theorem A.
3. J. Lee, [Flexible numerical characteristic gluing to extremal Reissner–Nordström black holes](https://arxiv.org/pdf/2609.22518v1), Note Added, §2.2, Table 1 and §5.
4. M. Gadioux, H. S. Reall and J. E. Santos, [Formation of extremal Reissner–Nordström black holes: insights from numerics](https://arxiv.org/pdf/2512.10008v3), §§2–4.
5. S. Hod and T. Piran, [The third law of black hole thermodynamics and the mass-to-charge ratio of scalar fields](https://arxiv.org/pdf/2609.30170v1), Eq. (3).
