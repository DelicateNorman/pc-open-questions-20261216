# Necessary conditions, exact seven-event count and an infinite positive example

Use the [problem's](statement.md) normalization throughout. The following are partial results for review, not a full grammar.

## Coordinates

In a local lift set $x=(\theta_1-\theta_2)/2$ and $y=(\theta_1+\theta_2)/2-\theta_3$. Put $z=(2x,y-x,-y-x)$; its entries are the three cyclic differences. With center of mass at rest,
$$
V=3-\cos(2x)-2\cos x\cos y,\quad
\dot x^2+\dot y^2/3+V=11/2,
$$
$$
\ddot x=-\sin x(2\cos x+\cos y),\qquad
\ddot y=-3\cos x\sin y.
$$
The walls $z_i\in2\pi\mathbb Z$ have labels $3,1,2$ in that order. Away from their intersections they are pair coincidences. A tangency would keep that pair together identically by symmetry and uniqueness. We exclude such solutions. In the plane $z_1+z_2+z_3=0$ the walls tile by equilateral triangles. Each triangle has all three labels.

## No adjacent repeats

If two successive events have the same label, the intervening arc is inside a single triangle with both endpoints on the same side. After relabeling and choosing lifts and orientation this is the side $x=0$ of $0<x<\pi$, $x<y<2\pi-x$. No endpoint is a vertex. Thus $x/\sin(y/2)$ vanishes at the endpoints and has a positive interior maximum. At such a maximum write $s=\cos x$, $t=\cos y$; $-1\le t<s$. The vanishing first derivative implies $\dot x=x\dot y\cot(y/2)/2$. The second derivative divided by the function equals
$$
-\frac{\sin x}{x}(2s+t)+\frac32 s(1+t)+
\frac{3(3/2+2s^2+2st)}{4+3x^2(1+t)/(1-t)} .
$$
The last term is positive by the energy: $V=(9-| \sum_i e^{i\theta_i} |^2)/2\le 9/2$. If $s<0$, use $\sin x/x\ge(1+s)/2$ from $\tan(x/2)\ge x/2$, and $2s+t\le3s$, to see that the first two terms sum to a nonnegative number. If $s\ge0$ and $2s+t\le0$ positivity is immediate as well.

Otherwise use $\sin x/x\le1$ and $x^2\le(\pi^2/4)(1-s)\le (5/2)(1-t)$, by the decreasing sinc on $[0,\pi/4]$. Thus a lower bound is obtained by using $1$ for the sinc and $4+(15/2)(1+t)$ in the denominator. Multiply this bound by $46+30t$ to get
$$
P=24s^2+45st^2+78st-23s-30t^2-46t+18.
$$
For $s\le2/3$ it is concave in $t$; otherwise it is increasing on $[-1,s]$ since $P_t(s,-1)=14-12s>0$. At the ends:
$$
P(s,-1)=2(12s^2-28s+17),\quad
P(s,s)=3(15s^3+24s^2-23s+6).
$$
Both are positive on $[0,1]$ (the two quadratics have negative discriminants). This contradicts the maximum.

## A longer exclusion

Consider $abcabca$ for three distinct labels. The first two crossings are on two edges sharing some vertex. After crossing the second, of the two remaining edges in the next triangle, the one incident to this vertex has the third label: the reflection of the first edge through the second changes its direction to the third. The other edge has the first label. Induction shows that all seven crossings must go around the same vertex, always in the same sense. Each consecutive pair advances one sector.

Translate that vertex to zero, using the $2\pi$ lattice of differences. The six incident triangles form the closed hexagon $\max_i|z_i|\le2\pi$. The middle event and both end events are on one line; the endpoints are on the ray **opposite** the middle event. The intervening trajectory must stay inside the hexagon. Choose labels and a simultaneous sign so the middle event is at $x=0$, $0<y<2\pi$. Choose the time direction at that event with $\dot y\ge0$, reflecting $x$ alone if necessary so $\dot x>0$. These transformations preserve the equations and the target opposite ray. The energy gives initial velocities
$$
(\dot x,\dot y)=v(y)(\cos A,\sqrt3\sin A),\qquad
v(y)=\sqrt{7/2+2\cos y},\quad 0\le A<\pi/2.
$$
The [exit lemma and certificate](exit.md) show that in this direction the path is outside the hexagon at a positive time without having met the opposite ray before or at that time. This contradiction excludes all six relabelings.

There is a consequence for longer words. After choosing the first two distinct symbols, encode each new symbol by 0 if it repeats the symbol two places back, 1 if it is the third distinct symbol. Five consecutive ones are now impossible. Counting binary strings by the final run of ones gives growth at most $O(\lambda^n)$ with $\lambda$ the root in $(1,2)$ of $\lambda^5=\lambda^4+\lambda^3+\lambda^2+\lambda+1$. Thus the symbolic entropy per event is at most $\log\lambda<\log2$. This is not a bound per unit physical time.

## Infinite alternating words

A direct existence argument uses the Jacobi length
$$
\int\sqrt{11/2-V}\sqrt{dx^2+dy^2/3}
$$
on the cylinder $\pi/4\le x\le3\pi/4$, $y\bmod 2\pi$. Minimize over closed loops winding once in $y$. This is a smooth positive metric on a compact strip. A minimizer exists by taking constant-speed parametrizations of a minimizing sequence, using uniform compactness, preservation of winding under uniform convergence and lower semicontinuity of length.

It lies away from both boundaries: clipping $x$ to $[\pi/3,2\pi/3]$ cannot increase the Euclidean speed factor, and strictly decreases the metric factor outside that smaller interval since $V_x=2\sin x(2\cos x+\cos y)$ points inward there. Any excursion would give strict improvement. Thus the minimizer is an unconstrained closed geodesic. By the Maupertuis principle, or reparametrizing to $\dot x^2+\dot y^2/3=11/2-V$ in the length Euler equations, it gives a solution. Its differences return modulo $2\pi$ and the zero-momentum lift extends for all time.

It avoids the wall of label 3 and all vertices. Both $y-x$ and $y+x$ gain $2\pi$ in a period, so both remaining types occur and neither pair can remain permanently coincident. No adjacent repeats are possible, hence the code alternates. Relabeling gives all such codes.

## Exactly 186 possible length-seven words

Of $3\cdot2^6=192$ words with unequal neighbors the longer exclusion removes six. To check the converse at this length, [seeds.txt](seeds.txt) contains representatives found by a numerical search. For each row (canonical word, $i,j,n$), use the middle event
$$
x=0,\quad y=\pi i/(2n),\quad t=(j-n)/n,\quad
(\dot x,\dot y)=v(y)(\sqrt{1-t^2},\sqrt3\,t).
$$
[Witness verification](witness.py) integrates in both directions with Arb balls, reversing both velocities for backward integration. It checks the order of all three neighboring events on each side. Rotor permutations and time reversal then produce all 186: the script compares sets, not only sizes.

For details, at steps $h\le1/32$ it uses Taylor polynomials of degrees 23 and 22 for position and velocity, obtained by differentiating the sines and cosines of $2x,y-x,y+x$. The [coefficient bounds](exit.md) apply here with initial derivative bound 5 at every expansion and remainder point, since the true energy gives $|\dot z_i|\le\sqrt{22}$. The position remainder $a_{24}$ for a difference also suffices for $x,y$, each a half-difference or a half-coordinate. Likewise for velocity use $24a_{24}/h$; both bounds are computed for the largest step and remain valid on halving. At every step endpoint after time zero strict interval comparisons certify the three integer levels between consecutive multiples of $2\pi$. For $2x$ at time zero the initial side is determined by the sign of $\dot x$. No step can cross two distinct levels of one angle by speed, or the same level twice by the zero-spacing bound in the exit lemma. A step with multiple changes is subdivided; an ambiguous event order is never accepted.

These are finite witnesses, but each word occurs on a trajectory with the required two-sided infinite sequence of isolated pairs and no triples. Indeed transversality, separation and continuous dependence give an open tube of states on the reduced energy shell realizing the finite block. The shell is compact and regular with finite smooth invariant microcanonical measure of full support. States ever passing through a vertex form a null set: over a vertex the velocities form a circle, and flowing that circle for bounded times gives at most a smooth two-parameter image in a three-manifold. Use a countable union of time intervals. Persistent pair coincidences are also null. Almost every state in the tube returns to it at arbitrarily large positive and negative times by recurrence, giving the claim. This does not prove that a single trajectory sees every allowed word or that every block admits a periodic extension.
