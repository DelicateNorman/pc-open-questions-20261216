# The middle interval

Let $X$ count sequential occupations, $Y$ uniform MIS occupations. This comparison only uses concentration on different sides of a density gap. All claims here are for sufficiently large even side lengths; no uniqueness hypothesis or periodicity of a boundary phase is used.

## A one-sided local experiment

Use independent continuous uniform arrival times. For each vertex $z$ let $W_z$ indicate acceptance at $z$ when the same times are processed only in the induced graph on its radius-three diamond. Then $X\ge\sum_z W_z$ pointwise. Indeed, in that diamond every occupied even-distance site of the restricted process is occupied in the full process, and every odd-distance site occupied in the full process is occupied in the restricted one. Induct in arrival order: all neighbors of even-distance sites are inside, and the odd-distance boundary sites may have additional blockers only in the full process. This also explains why an even truncation radius would not work for this lower bound.

For $L\ge10$ the diamond is the 25-site planar diamond. The exact probability is
$$
 E W_z=\frac{708819192616379}{2038051653120000}>0.34779.
$$
To compute it, on an active graph containing the root, average over the first vertex. The root contributes one, neighbors zero, and any other choice deletes its closed neighborhood and recurses on the root component (relative orders remain uniform). [verify.py](verify.py) implements this recursion. [independent.py](independent.py) instead enumerates MISs containing the center by choosing one color, filling the other color greedily and checking maximality. It finds 161 and sums their exact ordered-prefix probabilities. For a prescribed independent set $S$ the probability its members are the **first** $|S|$ accepted sites in any order is
$$
 D(S)=\sum_{v\in S}\frac{D(S\setminus\{v\})}{|V\setminus N[S\setminus\{v\}]|},\qquad D(\varnothing)=1.
$$
Here $N[\cdot]$ is the union of closed neighborhoods, and $V$ is the diamond. The recurrence conditions on the last member of the prefix. If $S$ is maximal this is the final-set probability.

Color the centers with at most 85 colors so centers at graph distance at most six are different colors (a radius-six ball has at most 85 sites). Within each color the $W_z$ are independent. Thus for any $\epsilon>0$,
$$
 \Pr(X/N\le EW_z-\epsilon)\le e^{-2\epsilon^2 N/85}.
$$
In general, for centered sums of $N$ variables of interval length $w$ with at most $q$ color classes, a class of size $m$ contributes an exponential moment at argument $qt$ at most $\exp(q^2 t^2 m w^2/8)$ by Hoeffding's lemma. Hölder over classes then gives $\exp(qt^2Nw^2/8)$ for the whole sum at argument $t$. Optimize over $t$ of the appropriate sign. It suffices that the class bounds hold conditionally with the same deterministic upper or lower mean bound, conditioning separately for each color.

## Uniform MIS upper tail

Use the earlier [7-by-7 certificate](../jammed/density.md) from [proposal #2435](https://github.com/OpenRSI-Foundation/physics-commons/issues/2435), not an assertion of Gibbs uniqueness. For the uniform measure on compatible fillings of a window given its exterior, the corrected upper statistic $F_U$ has conditional expectation at most $0.3311-10^{-7}$ and range length at most $2.2$. Its proof uses only the finite compatibility groups. On the torus the sum of $F_U$ over every translated window equals $Y$ exactly: the density part counts each site with total weight one, and the strip differences telescope periodically.

Color anchors by greedily separating those at toroidal sup distance at most eight, using at most $17^2$ colors. Windows in one class are separated by graph distance at least three, so no nearest-neighbor star constraint meets two of them. Given the complement of their union the conditional uniform distribution factors, and the same local bound applies to each factor. Hence
$$
 \Pr(Y/N\ge0.3311)\le
 \exp[-2(10^{-7})^2N/(289\cdot 2.2^2)].
$$
The small constant is sufficient for an asymptotic comparison only.

## Inclusive thresholds

For every integer $j$ with $0.3311\le j/N\le0.34779$, both $\Pr(X\le j)$ and $\Pr(Y\ge j)$ are exponentially small uniformly, since the rational dynamic inequality is strict. Both $\Pr(Y\le j)$ and $\Pr(X\ge j)$ are therefore at least one minus an exponentially small quantity. After decreasing the exponent, this proves both proposed tail inequalities on this interval.
