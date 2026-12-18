# Finite checks at every cut

A certificate is a JSON object with:

* `weights`, one strictly positive integer $w_i$ per generator, common to both signs (normalize by $2\sum_i w_i$ for probabilities);
* `half`, the integer $m$ in $L=2m$;
* `partition`, the integer sum of weights of all closed words, each word weighted by the product of its letter weights;
* `cuts`, with row $k$ a list indexed from $0$ to $k$ giving closed word weight at each possible length $|X_k|$ for $0\le k\le m$;
* `square`, a numerator and positive denominator giving $\mathbb E_m R_m^2$ exactly (not divided by $m$).

Submit a nonempty list of such objects to [verify.py](verify.py). This small checker accepts $1\le n\le8$, $1\le m\le10$ and $(2n)^m\le 2500000$; it includes small-width calibration cases outside the question. The computation is exponential and is not an asymptotic decision procedure.

## Main computation

[walk.py](walk.py) stores the lexicographically least representative of the reduced [trace](traces.md) under ordinary signed integer order. Appending a letter can cancel only the rightmost dependent occurrence, if inverse. Dropping that maximal occurrence preserves lexical minimality: it has no successors, so deleting it does not affect the order in which greedy choices among other minimal occurrences are made. Otherwise insert the new letter. It is available after all earlier dependent occurrences have been emitted. Until then greedy choices cannot change; once available insert it just before the first larger letter, or at the end. All later choices retain their order since the new letter has no successors.

Let $C_t(x)$ sum weights of walks ending at $x$ in $t$ steps. Accumulate by right multiplication over all letters. We need only states of length at most $L-t$: a prefix exceeding this cannot be part of a closed word or contribute to any retained endpoint later by the triangle inequality. By symmetry, the remaining walk from $x$ to the identity has total weight $C_{L-t}(x)$. Thus row $k\le m$ is obtained by grouping the products
$$
 C_k(x)C_{L-k}(x)
$$
by length. Row totals must all equal the partition $Z=C_L(e)$. If $S_k$ is row $k$ dotted with squared lengths, [cyclic invariance](escape.md) and reversal give
$$
 \mathbb E_m R_m^2=\frac{S_m+2\sum_{k=1}^{m-1}S_k}{2LZ}.
$$
This formula counts **words** even when many words represent the same group element. Weighting the midpoint uniformly among reduced group elements is a different ensemble.

## Independent computations

[piles.py](piles.py) uses signed stacks with neighbor markers in the sense of Crisp, Godelle and Wiest, §2 (see [sources](statement.md)). A tile puts one sign in its own stack and a marker on each immediately neighboring stack. If the generator's stack instead ends in the opposite sign, cancel the tile by popping these entries. A visible sign means no later dependent occurrence blocks that letter. The neighboring top markers then exist, even if indistinguishable markers from commuting tiles have been interleaved.

Independent tiles can be swapped without changing the stacks of a reduced trace. Conversely one can peel off any exposed signed tile, recovering a representative, so this encoding is injective on reduced traces. The script propagates to the midpoint only, then counts suffix completions backwards from there. For each prefix state at the midpoint, the completion weight equals its prefix weight. For earlier times it is the weighted sum of completion weights over all next letters.

[diagrams.py](diagrams.py) builds every length-eight closed word on four generators from scratch. Pair the eight slots, decorate each pair by inverse letters, and require any two interlaced pairs to have independent indices. Necessity: in a full deletion history whichever of two interlaced pairs goes first must pass the intervening endpoint of the other. Sufficiency: take an innermost pair (containing no whole pair). Its intervening endpoints are all independent of it. Delete and repeat. The script counts 121,664 decorated matchings but only 89,792 distinct words; it deduplicates before weighting. For their prefixes through length four, it explores the whole graph of adjacent swaps and inverse deletions. Both length-eight cases agree exactly.

[controls.py](controls.py) includes two degenerate widths. For $n=1$ the bridge signs are sampled without replacement from $m$ of each sign, so distinct signs have covariance $-1/(2m-1)$. Thus $\mathbb E_m D_k^2=k(2m-k)/(2m-1)$ and $\mathbb E_m R_m^2=(2m+1)/12$. For $n=2$ with equal weights the graph is a four-regular tree. Each positive-radius vertex has one inward and three outward neighbors. This gives a scalar recurrence for weights per vertex, with sphere sizes $4\cdot 3^{j-1}$ for $j\ge1$. The tests also check reversal of the index ordering, uniform rescaling, and false or malformed claims including moves of mass inside a row that preserve its total and parity.
