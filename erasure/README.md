# Does a single planar Brownian sample determine a unique chronological arc?

The [question of Zhan](https://arxiv.org/pdf/1001.3189v1) is considered here **at the level of oriented simple curves**. We forget choices of an auxiliary time map. The issue is whether two different arc images can obey the chronological condition on the very same stopped Brownian path. The results below are deterministic checks, not a resolution under Wiener measure.

## A countable criterion

Rescale time linearly to $[0,1]$ for a continuous input $X$. Let $Y$ be a continuous injection on $[0,1]$ with the same ordered endpoints, contained in the range of $X$. For each $s$, write $L(s)=\max\{t:X(t)=Y(s)\}$. Then the following are equivalent.

1. There is a strictly increasing $w$ into $[0,1]$, possibly discontinuous, with $w(0)=0$, $Y(s)=X(w(s))$, and $Y[0,s]\cap X[w(s),1]=\{Y(s)\}$ for all $s$.
2. $L$ is strictly increasing.
3. For each rational $q\in[0,1]$, the last hit by $X$ of the **whole prefix** $Y[0,q]$ is at its tip $Y(q)$.

Indeed, in (1) if $u<s$ then $L(u)< w(s)\le L(s)$ since $Y(u)\ne Y(s)$. Under (2) take $w(s)=L(s)$ for $s>0$ and set $w(0)=0$. This proves (1), and (2) immediately gives (3). To go back from (3), note that $L$ is upper semicontinuous: along any converging sequence of parameters, every subsequential limit of last-hit times is a hit time at the limit parameter. For $u<s$, take rationals $u<q<q_j<s$ with $q_j\uparrow s$. Condition (3) and injectivity give $L(u)<L(q)<L(q_j)$, so $L(u)<L(s)$. This uses the prefix at each rational, not just pairwise comparisons between rational tips.

The candidate-pair test is Borel in the uniform topology. For each rational $q$ the maximum time of a prefix hit is upper semicontinuous on pairs with matching start, by compactness of the time intervals; testing its location at the tip is Borel. Inclusion of compact ranges is closed. Injectivity is a countable intersection of conditions of positive minimum separation for parameter gaps at least $1/n$. Unequal compact images are detected by positive Hausdorff distance. Thus the set of inputs with two distinct chronological arcs is the projection of a Borel set of triples in continuous path spaces, hence analytic and measurable under the completed Brownian law. An injective arc has a continuous inverse on its image, so matching images with matching endpoints means equivalence by increasing reparametrization.

For example, take $Y(s)=(s,0)$. Follow it to $s=2/3$, make a detour in the upper half disk to touch the axis at $s=\sqrt{2}/4$, retrace the detour to $2/3$, then finish the original segment. The detour can use two straight segments via $(1/2,1/4)$. Last times at rational tips are strictly ordered. But the last visit to the irrational point comes after the last visit to $1/2$. The whole-prefix test at $q=1/2$ detects it.

## An obstruction to passing from finite walks to continuous paths

![Two starts, one shared suffix and two different erased paths](arcs.png)

Here is a continuous path in the unit disk up to its terminal point with **two** valid arcs. Put $O=(0,0)$, $D=(3/4,0)$, $R=(1,0)$ and $t_n=2^{-n}$ for $n\ge1$. Write $A_n=(t_n,t_n/2)$ and $B_n=(t_n,-t_n/2)$. Set $X(0)=O$. For every $n\ge2$, on $[t_n,t_{n-1}]$ traverse four straight segments in equal times:

$$
A_n\longrightarrow A_{n-1}\longrightarrow B_n\longrightarrow B_{n-1}\longrightarrow A_{n-1}.
$$

On $[1/2,1]$ use $A_1\to D\to B_1\to D\to R$, again in four equal times. The shrinking strips ensure continuity at zero. In each strip only its upper and lower edges lie along the two rays; the diagonal and vertical connectors touch these rays only at endpoints.

One arc follows the straight segment from $O$ to $A_1$, then $D,R$. Another uses $B_1$ instead. On the upper arm the last exit from $A_n$ takes the next upper edge towards $A_{n-1}$ for $n\ge2$; on the lower arm the last exit from $B_n$ takes the next lower edge towards $B_{n-1}$. The interiors of these edges are traversed once. The last exit from either bend at level 1 goes to $D$ (the lower edge to $D$ is traversed last in that direction), and the last exit from $D$ goes to $R$. This gives strict last-time order on each arm all the way from the common start, including the jumps at vertices. Both satisfy (2).

Truncate at depth $N\ge2$. Replace only the initial piece up to $t_N$ by $O\to A_N$ or $O\to B_N\to A_N$, taking equal times per segment of the replacement. The two paths and the limit stay in $[0,t_N]\times[-t_N/2,t_N/2]$ on the changed interval. Each approximation is therefore within $\sqrt{2}\,t_N$ of the limit uniformly. Yet chronological erasure follows the upper arm in the first case and the lower in the second: after the initial choice each last exit follows the corresponding arm. The distance from $A_1$ to the lower arc is $1/\sqrt{8}$ (minimized at $D$), so the erased images stay separated. These examples do not constitute a positive-probability Brownian event. Uniform closeness alone is insufficient.

## Reproduce and try to falsify the tests

Run `python3 verify.py` with assertions enabled (Python 3.12.3, standard library). To regenerate the diagram use `python3 -B plot.py` with matplotlib 3.11.2.

On a simple graph realized by embedded edges, any simple arc in the trace between vertices follows whole edges. For a walk without pauses taking one unit per edge, an arc step $p\to q$ must have the last visit to $p$ before the last visit to the unoriented edge midpoint, itself before the last visit to $q$. This is also sufficient edge by edge: a final traversal in reverse would end at $p$ after that midpoint, and a final forward traversal orders all interior last visits. The code compares this criterion against a stack algorithm for all 9,840 words of lengths 2–8 on four labels without consecutive repeats and with distinct endpoints. Of 49,200 candidate simple arcs, 39,360 fail and the sole survivor per word agrees with the stack. In ABACB the final A precedes the final B, but the direct edge AB fails; its midpoint was visited too early. The answer is ACB.

For the two truncations at eight depths through 32 the code checks absence of unintended edge intersections, the disk constraint, both erasure algorithms, rejection of the opposite arm and the squared separation, all with exact arithmetic. A separate forward last-exit calculation also agreed through depth 80 on selected examples. These finite tests do not estimate the probability in the question.

## Sources and credit

- [Zhan, §1 and Theorem 2.1](https://arxiv.org/pdf/1001.3189v1): chronological condition and existence for the plane.
- [Berestycki and Sauzedde, Theorems 1.1–1.2 and §7](https://arxiv.org/pdf/2602.04673v1): forward coupling and joint approximation; their inverse questions are related, not assumed equivalent.
- [Cai, Theorem 1.8](https://arxiv.org/pdf/2607.18070v2): uniqueness of a chordal **law** under independent loop decoration.
- [Cai, Croydon, Li and Shiraishi, Remark 1.8](https://arxiv.org/pdf/2612.24071v1): pathwise question explicitly open in two and three dimensions.

Screened Commons, public issues, arXiv, OpenAlex including citing works, DataCite and GitHub on 16 December 2026. No matching solution located; searches cannot establish absence. Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) are Commons proposers, 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code and drafting. [Redacted research excerpts](trace.jsonl). Original text, data and diagram: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to the cited authors.
