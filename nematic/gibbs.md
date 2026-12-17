# Consequences for Gibbs measures on the plane

Use the [pressure notation](pressure.md) and the [optional source](upper.md). Hold $b,\mu$ fixed with $\mu\ge2b$. A density for a periodic Gibbs measure means the average over a period cell of the expected local count per vertex. For bond counts use each bond once. The periods can depend on temperature unless explicitly restricted.

## Finite-volume comparisons

For each fixed positive temperature and fixed tilts, the interactions in the log weights are bounded and of finite range apart from the matching constraint. Their periods divide two. The torus log partition functions divided by volume converge along even side lengths; the same limit is obtained with any admissible fixed exterior. Here is the boundary argument.

Use as free box sum the sum on internal edges only with no crossing dimers and with interactions anchored in the box, filling the outside by vacancies. Comparing this to a torus, cutting crossing dimers changes only $O(n)$ local terms and has at most $\exp(O(n))$ preimages, and a free matching is itself allowed on the torus. With fixed exterior, including fixed crossing edges, only boundary vertices can be forbidden to internal dimers. Deleting the dimers incident there maps any free matching to an allowed one with the same multiplicity bound. Conversely any admissible internal choice is free after dropping exterior data. The sum of local terms can also include all anchors whose terms see the variable edges, at $O(n)$ log cost. The constants may depend on the thermodynamic parameters but not on the exterior. In particular the shifted form is valid for conditional weights: the cyclic counting identity for differences between two local configurations only uses cancellation of endpoint terms, and holds for any finite change in the plane.

For existence, tile large free boxes by even squares of side $m$, apart from a boundary strip of width less than $m$. The same cutting argument along internal seams bounds the log discrepancy from the sum over tiles by $O(n^2/m+nm)$, including the untiled strip (bounded choices per site, or leave it empty for the lower bound). Thus the limsup and liminf per site differ by $O(1/m)$ for each even $m$, proving convergence. These comparisons justify taking special multiples in the strip estimates while keeping temperature fixed.

In any periodic DLR law for the untilted model denote the densities by $\rho_U,\rho_B,\rho_D$ and write $\bar G$ for the spatial average of the expected source including its coordinate parities (use a common period). Jensen's inequality for the conditional expectation of the exponential tilt in the box, followed by averaging the exterior and sending $n\to\infty$, gives
$$
 (\log a)\rho_U+(\log c)\rho_B+(\log d)\rho_D+\eta v\bar G
 \ \le\ P_q^\eta(a,c,d)-P_q(1,1,1).
$$
Indeed the conditional exponential moment is the ratio of the two box sums with the same exterior. All boundary errors vanish before low temperature is taken. Periodicity is only used to identify the spatial averages.

## Densities

The [pressure limit](pressure.md) gives the following statements uniformly over periodic Gibbs laws, by choosing fixed tilts and then letting $q\downarrow0$:

* $\rho_D=o(v)$ by taking $d>1$ alone.
* $(\rho_U+\rho_B)/v\to F(u,1)$ by taking $a=c=e^s$, $d=1,\eta=0$, using homogeneity, then taking $s\to0$ from both sides.
* For $\mu>2b$, $\rho_U=o(v)$ by taking $a>1$ alone; hence $\rho_B/v\to1/\pi$.
* At $\mu=2b$ both species contribute at order $v$. In fact
$$
 \liminf \rho_U/v\ \ge\ (3/4-1/8-1/\pi)/\log 4,\qquad
 \liminf \rho_B/v\ \ge\ (3/4-1/2-1/(4\pi))/\log 4.
$$
Use $a=1/4$ or $c=1/4$ separately, and the upper and lower bounds on $F$.

In a translation-invariant law the probability of seeing any drawn edge near the origin tends to zero by these estimates: the total edge density is at most $4\rho_U+6\rho_B+\rho_D$. Thus any weak limit as $\beta\to\infty$ is supported on full parallel tilings, horizontal or vertical. This applies also to the translation averages of periodic laws.

## Selection of the limiting row law, $\mu>2b$

Let $\nu$ be the [sine-kernel bit law](chain.md). A horizontal full tiling has constant $s_{x,y}$ along each row. Define $Q_H$ by choosing those row bits jointly from $\nu$ and reconstructing the horizontal tiling; define $Q_V$ by exchange of axes. Both are invariant under all translations, because shifts act by shifts of the row index and/or global bit complement.

**Theorem.** For fixed $\mu>2b$, every weak subsequential limit of translation-invariant Gibbs laws is a convex combination of $Q_H,Q_V$. The same holds for periodic Gibbs laws if a common full-rank period sublattice works throughout the sequence.

Indeed let $g$ be any word indicator minus its $\nu$ probability. At $a=c=d=1$, combine the Jensen inequality with [upper bound (1)](upper.md) for each fixed nonzero $\eta$. Subtract the untilted limit $1/\pi$, divide by $|\eta|$ and use $E_R/(2R)\to1/\pi$. Taking even $R\to\infty$ and then $\eta\to0$ with either sign, the [near-maximum estimate](chain.md) yields $\bar G\to0$.

Pass to a weak subsequential limit of translation-invariant laws. It is supported on the two full orientations as above, and its conditional law on either orientation of positive mass is translation invariant (the conditioning event is invariant). On the horizontal event the staggered row bits therefore have a complement-invariant distribution, by horizontal translation. Equivalently for the source, the four parity-class expectations agree there: evaluation at a translated anchor differs after translating the tiling back only by possible complementing, which does not affect the expectation. On the vertical event the source vanishes. Since these four source expectations concern local variables, their average converges under weak convergence. It follows that conditional on horizontal tiling the row law assigns every word its $\nu$ probability. By exchange of axes the vertical conditional law is fixed as well.

For a common period lattice, let $Q$ be any weak limit and average it over coset representatives. The averaged approximants are translation-invariant Gibbs measures by convexity and translation covariance, so the average of $Q$ is the mixture just found. The two orientation masses are unchanged by averaging. On each orientation of positive mass the respective limiting law $Q_H$ or $Q_V$ is ergodic for that period lattice: the lattice contains a nonzero even transverse translation, under which the bit process is mixing. Hence it is extreme among invariant probabilities for that lattice. Each translated conditional measure of $Q$ in the finite average must equal this law. This proves the theorem.

For example in the horizontal component the chance that two adjacent rows choose the **same physical pairing parity** is $1/2+2/\pi^2$: the staggered bits must be opposite, and their joint one probability is $1/4-1/\pi^2$.

The proof does not control a possibly vanishing preference for one parity at each finite temperature. It gives no claim of finite-temperature DLR extremality or uniqueness, and no identification of the row law at $\mu=2b$. It does not control unaveraged limits with unbounded periods.
