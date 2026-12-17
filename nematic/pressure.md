# The two-dimensional pressure at and above the crossover

We use [the matching model](statement.md) of He (Model II). All pressures below are logarithms per vertex, without division by $\beta$. These are partial results for review. The order of limits is the plane first, then low temperature. Put
$$
 q=e^{-\beta b/2},\quad v=q^6,\quad r=\mu/b\ge2,\quad w=q^{r+4},\qquad
 u=\lim_{q\downarrow0} w/v .
$$
Thus $u=0$ for fixed $r>2$ and $u=1$ at $r=2$. The pressure proof also works for $r=r(q)\ge2$ whenever this limit exists.

On a large even square torus of side $n$, denote the site labels by $H,V,U$ for horizontally covered, vertically covered and uncovered. Use the same letters for their indicator functions. Write $N=n^2$. After adding $(\mu+2b)N/2$ to the energy, the weight is
$$
 q^{(r+2)\#U+\operatorname{TV}_x(V)+\operatorname{TV}_y(H)} .
$$
Here a total variation counts unequal bits along all bonds in the indicated direction. Indeed the links rewarded in the original Hamiltonian are precisely $VV$ horizontal bonds and $HH$ vertical bonds. In each cyclic line the number of adjacent pairs of ones equals the number of ones minus half the number of transitions. This also verifies the factor of two in the shift (compare He, (2.5)–(2.10)). The matching, including the actual partners, is still summed over.

Draw dual edges across bonds whose labels differ **or** whose endpoints are both $U$. Use connectivity by shared dual vertices. Call a component of six edges enclosing a transverse dimer a pair event (one dimer, two sites) and write $B$ for the number of such events, in either orientation. Let $D$ be the number of edges in components of at least seven edges. Both counts are sums of bounded local functions: the bounded component tests require only a fixed radius, and each pair event can be counted at its dimer. This convention applies also in the infinite plane. The geometry is proved [here](upper.md).

Multiply the shifted weight by $a^{\#U}c^B d^D$ for arbitrary fixed positive $a,c,d$ and call the pressure $P_q(a,c,d)$. These parameters are counting variables, not changes to the question.

## Result

On an open chain of $R$ bits let $X_i$ flip bit $i$ and let $Y_{i,i+1}$ interchange $00$ with $11$ and annihilate $01$ and $10$ on the indicated sites. Define
$$
 K_R(x,c)=x\sum_{i=1}^R X_i+c\sum_{i=1}^{R-1}Y_{i,i+1},\quad
 L_R(x,c)=\lambda_{\max}(K_R(x,c)),\qquad
 F(x,c)=\lim_{R\to\infty} L_R(x,c)/(2R).
$$

**Theorem.** The limit of $P_q(a,c,d)/v$ is $F(au,c)$, independent of $d$. In particular for **fixed** $r>2$ it is $c/\pi$. For $r=2$ and $a=c=1$ it lies between $3/4$ and $1/2+1/\pi$; [integer witnesses](crossover.md) sharpen this to the open interval $(0.769,0.773)$.

The chain limit exists: joining two chains costs at most $c$ in norm, so the maximum eigenvalues are additive up to $c$ (apply subadditivity to $L_R+c$). In fact $|F-L_R/(2R)|\le c/(2R)$ by joining copies. The all-plus product vector gives $F(x,c)\ge x/2+c/4$. The triangle inequality gives $F(x,c)\le x/2+F(0,c)$, and the [chain computation](chain.md) gives $F(0,c)=c/\pi$.

For existence and boundary comparisons for classical pressures see [the Gibbs argument](gibbs.md). Below we may take $n$ through arbitrarily divisible multiples, at fixed $q$.

## Lower bound

Use strips of $R$ consecutive horizontal rows, leaving one buffer row between strips. Buffer rows have a fixed full horizontal tiling. Split each strip into blocks of $M+2$ columns, $M$ even. In each block require all sites to be horizontal except optionally **one** vacancy or **one** vertical dimer in the middle $M$ columns; the dimer stays inside the strip. Thus each event has a full ring of horizontal neighbors, even diagonally, and the drawn components are disjoint. Their weights are $aw$ and $cv$: one vacancy has two jumps in addition to its vacancy cost; a vertical dimer has six jumps. There is no large component.

A cut records $R$ bits for horizontal dimers crossing it. Each ordinary column complements all bits. On an event site the incoming and outgoing bits must both be zero; elsewhere the rule is unchanged. Hence the block transfer is exactly
$$
 I+(M/2)v K_R(aw/v,c).
$$
For a specified flip the event is allowed in one of the two column parities, in $M/2$ positions. A paired flip requires equal input bits. A strip contributes the trace of a power of this matrix. Taking the power even, the trace is at least the corresponding power of its top eigenvalue. The resulting lower bound on $P_q$ is
$$
 \frac{\log(1+(M/2)v L_R(aw/v,c))}{(R+1)(M+2)}.
$$
Divide by $v$, take $q\downarrow0$ at fixed $R,M$, then $M\to\infty$, then $R\to\infty$. This proves the lower bound. The matching [upper bound](upper.md) does not assume that finite-width computations approximate the plane uniformly in temperature.
