# What goes wrong on an odd cycle?

Use $-1<b<1$ and the normalization of the [statement](statement.md). The following concerns a specific reduction route. It does not preclude other classical algorithms, other decompositions of the local interaction, or a different approximation of the entire partition function.

## A quantitative obstruction

Consider the [trace circuit](bipartite.md) with original gates $G_e=I-t_e K_b$, $0<t_e\le1/4$. Assign a one-qubit unitary basis to every wire segment, with arbitrary variation between occurrences of a site. The same basis is used at the two ends of a segment, so it cancels upon contraction. At a node with input bases $U_1,U_2$ and output bases $V_1,V_2$ the matrix becomes
$$
M=(V_1\otimes V_2)^\dagger G_e(U_1\otimes U_2).
$$
Measure its operator norm distance $\epsilon_e$ to any chosen number-conserving gate $N$, meaning $[N,Z\otimes I+I\otimes Z]=0$. No sign or weight conditions on $N$ are needed. In particular the six-vertex gates of the bipartite construction qualify. Distances are on the displayed scale, without rescaling individual gates.

**Claim.** In each sweep, call a gate bad if $\epsilon_e\ge t_e(1-|b|)/8$. Deleting the endpoints of the bad gates makes the interaction graph bipartite. In particular, if $\nu$ is the minimum number of vertices whose deletion yields a bipartite graph, a sweep has at least $\nu/2$ bad gates. With $t_e=\tau w_e/(2m)$, summing over all $2m$ sweeps on a nonempty graph gives
$$
\sum_{\rm occurrences}\epsilon_e\ge
\frac{\tau(1-|b|)\nu\min_e w_e}{16}.
$$
Thus refining this product cannot drive the **sum of local norm errors** to zero for a fixed nonbipartite input at fixed $\tau>0$. This does not lower bound the final trace error.

**Proof.** Write $A=U_1 Z U_1^\dagger\otimes I+I\otimes U_2 Z U_2^\dagger$ and define $B$ with the $V$ bases. Suppress edge subscripts. With $D=BG-GA$, subtracting the equation for $N$ gives
$$
\|D\|_F\le 2\|D\|_{\rm op}\le 8\epsilon.
$$
In the Bell basis $(\phi^+,\psi^-,\psi^+,\phi^-)$ the diagonal of $G$ is
$$
1,\quad 1,\quad 1-t(1+b),\quad 1+t(1-b).
$$
All entries lie in $[1/2,3/2]$, and distinct entries are separated by at least $g=t(1-|b|)$.

Let $A_{\rm off}$ be the part joining different eigenvalue blocks. For entries $i,j$ with eigenvalues $l,r$, the two directions contribute
$$
|rB_{ij}-lA_{ij}|^2+|lB_{ij}-rA_{ij}|^2
\ge \frac{(l^2-r^2)^2}{l^2+r^2}|A_{ij}|^2
\ge g^2|A_{ij}|^2
$$
by Hermiticity and minimization over $B_{ij}$. The same holds with roles exchanged. Hence $\|A_{\rm off}\|_F^2,\|B_{\rm off}\|_F^2\le2\|D\|_F^2/g^2$. Also $D+D^\dagger=\{G,B-A\}$, so $\|B-A\|_F\le2\|D\|_F$ by the eigenvalue lower bound.

Each of the six matrices $P\otimes I\pm I\otimes P$ for $P=X,Y,Z$ occupies one different unordered off-diagonal Bell pair, as can be checked directly or in [gauges.py](gauges.py). The only pair in a repeated eigenvalue block corresponds to $Y\otimes I-I\otimes Y$. Let $u,v\in[-1,1]$ be the $Y$ coefficients in the two input Pauli vectors. Since each is a unit vector,
$$
\|A\|_F^2=8,\quad
\|A_{\rm off}\|_F^2=8-2(u-v)^2.
$$
At a good gate $\|D\|_F<g$, hence $|u-v|>\sqrt3$. The two coefficients have opposite signs and each has magnitude greater than $\sqrt3-1$. The same holds at the output. No sign can change along a site through this gate: a sign switch would give $\|B-A\|_F>4(\sqrt3-1)$ from that one Pauli coefficient, contradicting $\|B-A\|_F<2g\le1/2$.

A vertex untouched by bad gates in the sweep thus has a consistent sign through the sweep. Adjacent surviving vertices have opposite signs. This proves the claim, including for choices of bases that vary with the time discretization.

## Exact, possibly nonunitary bases

Even allowing invertible complex single-wire changes with inverses at the opposite ends, exact number conservation at every gate forces bipartiteness. Use similarity transforms of $Z$ for the local charges. Now $BG=GA$ with possibly non-Hermitian charges. On each unordered Bell pair the two directed entries of a local charge are proportional to the same scalar, with the same fixed nonzero ratio for input and output. This follows from the six disjoint supports above. Thus on a pair with eigenvalues $l\ne r$ that scalar must vanish: the two equations require factors $l/r$ and $r/l$ simultaneously. Only the repeated pair survives, and its scalar is unchanged. The single-site charges square to $I$, forcing opposite coefficients $\pm1$ along $Y$, propagated without change on each site. Conversely the displayed bipartite rotation suffices.

## A spectral negative control

On the unit triangle, blindly using $D_b$ on all three edges is wrong even for the ground energy. The characteristic polynomials of the sums of the three $K_b$ and of the three $D_b$ terms, respectively, are
$$
(u-b)^4(u^2-4bu+3b^2-3)^2,\qquad
u^2(u-2b+2)^2(u-2b-1)^4.
$$
See [exact expansions](gauges.py). The minima are $2b-\sqrt{b^2+3}$ and $2b-2$. The first exceeds the second by $2-\sqrt{b^2+3}>0$ in the interior. At $b=0$ the obstruction still applies to this reduction, even though the XY algorithm already works.
