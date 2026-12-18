# Counting static configurations on the square torus

Throughout $L$ is even and large, $N=L^2$, and $Z_L$ counts maximal (inclusion-wise) independent sets, or MISs. We use natural logarithms. The limits below only need a liminf and a limsup. Related transfer methods: [Oh](https://arxiv.org/abs/1709.03678v1) and [Wang, Barg and Kashyap, §4 and Appendix D](https://arxiv.org/abs/2510.19746v2). Their Theorem 4.2 uses base two. We give independent integer certificates with explicit boundary handling for this application.

We claim
$$
 \frac{\log(1537/100)}{13}
 \le \liminf\frac{\log Z_L}{N}
 \le \limsup\frac{\log Z_L}{N}
 \le \frac{\log(2733/100)}{14}.
$$

## A lower bound using separated rectangles

Pack $\lfloor L/13\rfloor$ disjoint rectangles of width 12 and height $L-1$ with a column of clearance between successive rectangles, including across the periodic seam. Omit the last torus row. Each rectangle is an induced open grid and no two share an edge. Pick any MIS in each and extend their union to a torus MIS by adding available sites. Already empty sites **inside** the rectangles have occupied neighbors there, so this recovers all choices by restriction. There is no multiplicity penalty for the extension.

Count rectangle fillings by row states $(x,r)$:
* $x$ consists of the occupied positions, with no consecutive ones.
* $r$ contains sites still requiring occupation in the next row. It is disjoint from $C(x)$, the horizontal closed neighborhood of $x$. Since next-row occupations are independent, $r$ also has no consecutive ones.

Use all such pairs. A transition to $(y,t)$ requires $x\cap y=\emptyset$, $r\subseteq y$, and
$$
 t=J\setminus (C(y)\cup x)
$$
where $J=\{0,\ldots,11\}$. Let $A$ be the zero-one adjacency matrix with old states indexing rows. Begin with the alternating row occupying even positions and no requests, which is valid with nothing above. End with no requests; write $b$ for that indicator vector. Thus $(A^{L-2} b)_{\rm start}$ counts completions.

There are 5,461 states and 75,153 transitions. With $f=A^{24}b$ the check gives $f>0$ and $Af>(1537/100)f$ entrywise. Iteration lower bounds the number of completions by a positive constant times $(1537/100)^{L-1}$ for large $L$. Packing the rectangles gives the first bound.

## Two-seam upper bound

We adapt the two-seam method of [Wang, Barg and Kashyap, Appendix D.2](https://arxiv.org/abs/2510.19746v2), following Forchhammer and Justesen. Here is a direct justification for the torus that does not assume a symmetric transfer matrix.

Let $T$ have states $(u,v)$ of adjacent compatible independent columns of height $L$ with **vertical wrap**. Use a zero-one transition to $(v,w)$ when every site of $v$ is occupied or dominated within these three columns. Then $Z_L=\operatorname{tr}(T^L)$: the columns are labeled; no quotient by cyclic shifts. For $p=7$ put $D_L=\|T^p\|_F^2$. By the spectral radius bound and dimension at most $4^L$,
$$
 Z_L\le4^L D_L^{L/(2p)}.
$$
Indeed $\rho(T)^p=\rho(T^p)\le\|T^p\|_F$. The entries of $T^p$ count paths with fixed first two and last two columns. Squaring and summing counts pairs of strips of width $p+2$, sharing exactly those two pairs of boundary columns in the sense of identifying their labels. The interiors need not differ.

Read such a pair by rows. The two horizontal paths of sites in a row have labels
$$
 (0,1,2,\dots,p-1,p,p+1),\quad
 (0,1,p+2,\dots,2p-1,p,p+1).
$$
Use the union of the two path edge sets to test independence. For an occupied row mask $y$, let $M(y)$ be the union of the sets of middle labels of all-empty consecutive triples on either path. Thus labels $0,p+1$ never require domination. A shared inner label ($1$ or $p$) needs vertical help if **at least one** copy lacks horizontal coverage. This distinction matters since the two copies must each be legal in their own strip.

Use states $(x,r)$ with $x$ independent and $r$ an independent subset of $M(x)$, the requests still outstanding after the preceding row. Transition to $(y,t)$ when
$$
 x\cap y=\emptyset,\qquad r\subseteq y,\qquad t=M(y)\setminus x .
$$
With adjacency matrix $A$, $D_L=\operatorname{tr}(A^L)$. A legal pair fixes its requests uniquely also at the seam. Conversely, in a closed path every request is satisfied and every column test of $T$ holds. No coverage requirement is accidentally added at the outer labels.

There are 13,812 states and 316,038 transitions. With $f=A^{24}\mathbf1$ the check gives $f>0$ and $Af<(2733/100)f$. Hence $\rho(A)<2733/100$, by scaling rows and columns with $f$ to bound the row sums. Since $D_L\le13812(2733/100)^L$, the desired bound follows. [Seam checks](seams.py) evaluate both presentations for small parameters.

## A tempting but invalid alternative

Recording only black sites at a strip's two extreme columns, with all bits recorded elsewhere, does determine the torus configuration. But the next column inward may have an empty black site covered **only** by a dropped white bit. Thus one cannot demand coverage there in the recorded strip. On the side-20 torus occupy exactly $x+2y=3\bmod5$. Every closed neighborhood contains one occupied site. At row zero, column 12 is covered only by column 13, a lost white bit in a strip on columns 0 through 13. No estimate above uses the dropped-bit constraint.
