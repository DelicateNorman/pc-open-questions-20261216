# Exhausting the three-group case through six sites

Use the notation of [the reduction](three.md). Its stability criterion is strict, an important point for the following computations. Exclude one or two groups and singular configurations as in [geometry](geometry.md). The remaining population triples have positive integer entries, $a+b+c\in\{3,4,5,6\}$, and we can take $a\le c$ by reversing the order and reflecting. There are 13 such triples.

## First formulation

Parametrize positive $P,Q$ with $PQ>1$ by $y=P^2>0,\ e=PQ-1>0$ (here $y$ is a polynomial variable, not the second angle). This covers the whole domain. In [cells.py](cells.py) substitute
$$
 U=\frac{e^2a^2}{b^2(1+y)},\quad V=\frac{e^2 c^2 y}{b^2(y+(1+e)^2)}.
$$
To avoid radicals the code works with $PH=(y+1+e)/e$, $PM,PI,yD$. It tests positive $W,G$ and negative
$$
 F=C(PM)^2-(PI)(PM)L+(yD)L^2=-yL^2J/C.
$$
All denominators removed are positive. In particular candidates with infinite height, zero stability margin or nonpositive tangents cannot pass.

## Why the finite test suffices

The following real-algebraic test needs only **open** cells.

1. Factor the three numerator polynomials over the rationals, retaining distinct factors. For every factor involving the inner variable $y$ project to $e$ its leading and constant coefficients and discriminant (or resultant with its derivative); also project all pairwise resultants. Include all factors in $e$ alone. An isolated factor $y$ does not matter inside the positive quadrant. Other projected polynomials are nonzero by irreducibility, distinctness and characteristic zero.
2. Off the positive roots of this finite projection family, in each connected interval of $e$, the fiber roots in $y>0$ vary continuously, stay simple for each factor and cannot meet, come from infinity at an interior parameter or cross zero. Indeed the leading coefficient stays nonzero, simple roots persist by the implicit function theorem, and a complex pair could become real only via a collision. The ordered roots therefore define strips on which all three input signs are constant.
3. At a rational sample of every such interval, take a rational sample between each pair of successive positive roots of the fiber polynomials, also sampling the first and last intervals. Checking these signs suffices: any solution of strict inequalities has a neighborhood and hence some point off the projected roots and all fiber roots. There is no need for an assertion about signs on a section itself.

The first implementation uses SymPy's joint univariate real-root isolation with strict separation, including zero in the list of roots to separate. The rational sample points lie strictly between isolating intervals. All tests use exact arithmetic.

## Independent formulation

[reverse.py](reverse.py) starts with the three rows of the population matrix, subtracts the last row and removes the last coordinate, i.e. acts on differences relative to the last group. It uses outer variable $y$ and projects out $e$ instead. Put $d_0=b^2(1+y)(y+(1+e)^2)$ and $G_0=d_0^2G$. After multiplying the quotient of the complex Laplacian divided by $r$ by the positive factor $2abc\,d_0 e/T$, its form is
$$
 R-\mathrm i\sqrt{G_0/y}\,Z.
$$
The real matrices $R,Z$ are computed in the code. With $t=\operatorname{tr}R>0$, $i_0=\operatorname{tr}Z$, and $d=\operatorname{tr}((\operatorname{adj} R)Z)$, the same real-product criterion applied directly to this matrix gives
$$
 y t^2\det R + G_0[d(t i_0-d)-t^2\det Z]>0 .
$$
This is only a stability test when the separate feasibility conditions hold.

Here root isolation uses integer Bernstein coefficients and the Descartes rule of signs. Map the positive half-line to $0<u<1$ by $x=u/(1-u)$, and multiply a square-free product of degree $k$ by $(1-u)^k$. Its Bernstein coefficients are its original monomial coefficients divided by $\binom kj$. After clearing denominators, subdivide at midpoints by repeated adjacent addition with power-of-two rescaling. The sign variation on any subinterval bounds the number of interior roots with even difference, by mapping that subinterval back to the positive half-line. At zero variations use one midpoint; at one variation with strictly interior nonroot endpoints, use both endpoints as sign samples. Otherwise subdivide again. Exact subdivision-point roots need not themselves be sampled. All outputs have nonzero evaluations. Neither procedure approximates an algebraic root with a floating-point value.

Both executions exclude every triple through six sites; both also find feasible open cells for $(1,5,1)$ and $(1,1,5)$. The printed counts refer to sampled cells or test points, not the number of all components of the feasible region. The two methods share symbolic polynomial arithmetic in SymPy; they differ in the stability expression, projection direction and univariate sign method. See the [execution excerpts](trace.jsonl).
