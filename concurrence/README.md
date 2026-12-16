# Can sharing qubits improve the cross-cut concurrence sum?

[Dong, Zhang, Song, Ye and Wang, Conjecture 1](https://arxiv.org/pdf/2612.20358v1) asks for the upper boundary at fixed purity when **all** cross-cut pairs count. Their Theorem 5 concerns only a prescribed matching. This note gives a restricted bound and a way to certify a strict violation, not a solution of the full conjecture.

## Normalization

For $2\le m\le n$, define $P=\operatorname{tr}\rho_A^2$ and $y=\sum_{i=1}^m\sum_{j=1}^n C(\rho_{A_i B_j})^2$, where $C$ is two-qubit concurrence. For nonnegative $a=(a_0,\ldots,a_m)\ne0$ write

$$
N=\sum_k\binom{m}{k}a_k^2,\quad
R=\sum_k\binom{m}{k}a_k^4,\quad
S=\sum_{k=0}^{m-1}\binom{m-1}{k}a_ka_{k+1}.
$$

The paired family has amplitude $a_{|z|}/\sqrt N$ on $|z\rangle_A|z\rangle_{B'}$ with $B'$ the first $m$ qubits of $B$, and pure product spectators. Tracing $B$ gives a diagonal marginal with purity $R/N^2$. Each matched pair is supported on $00,11$ with coherence $S/N$ and concurrence $2S/N$ by the spin-flip formula. On tracing out the rest, every unmatched cross pair is diagonal. Thus $U_m(P)$ is the maximum of $4mS^2/N^2$ subject to $R=PN^2$.

## A restricted comparison via qubit channels

For every state of Schmidt number at most two across this cut,

$$
y\le 2(1-P)\le 2m(1-P^{1/m})\le U_m(P).
$$

Schmidt number at most two means a convex combination of pure states of Schmidt rank at most two; this does not bound the rank of the mixed marginal. The first inequality uses the following two inputs.

* [Konrad et al., Eq. (10)](https://arxiv.org/pdf/0708.0180v3): for trace-preserving qubit channels $E,F$, $C((E\otimes F)(\omega))\le c(E)c(F)C(\omega)$, where $c(E)$ is the concurrence after applying $E$ on one half of a normalized Bell pair.
* [Osborne and Verstraete, Eq. (1)](https://arxiv.org/pdf/quant-ph/0502176v5): the sum of squared pair concurrences from one reference qubit to the other individual qubits is at most its tangle with the rest.

For a pure input of Schmidt rank at most two, choose local isometries $V_A,V_B$ from a logical qubit on each side that encode its Schmidt bases. The input is $(V_A\otimes V_B)|\phi\rangle$ for a logical two-qubit pure state. The channels $E_i$ and $F_j$ encode and trace out all but one output qubit on their respective sides. On the Bell state with one half encoded by $V_A$, the reference qubit is still maximally mixed and its tangle with the remaining system is one. Monogamy gives $\sum_i c(E_i)^2\le1$, and likewise for $F_j$. Applying the two-channel inequality to every pair and summing gives $y\le C(\phi)^2=2(1-P)$. For mixtures as specified, each squared concurrence is convex (concurrence is nonnegative and convex); purity is convex so $1-P$ is concave. This proves the first inequality. See also [Bai, Ye and Wang, Eq. (2c)](https://arxiv.org/pdf/0906.0430v2) for a related block inequality with rank restrictions.

The second inequality follows by factoring $1-P=1-t^m$ at $t=P^{1/m}$. For the last one, take $m$ identical pure qubit pairs with one-qubit purity $t\in[1/2,1]$. Their product has geometric layer amplitudes, purity $P$ and score $2m(1-t)$. Thus a pure counterexample must have Schmidt rank at least three.

There is also a block-product check. For a tensor product of $r$ disjoint pure blocks crossing the cut, each of Schmidt rank at most two, any pair from different blocks has zero concurrence. Pad with $m-r$ unit purities. By the first inequality in each block and arithmetic-geometric mean, $y\le2\sum_i(1-P_i)\le 2m(1-P^{1/m})$. This reasoning uses the product of the block purities; it does not assert the same bound for arbitrary mixtures of such products.

## Certifying a strict violation

Run from this directory with Python 3.12.3, SymPy 1.14.0 and (for numerical cross-checks only) mpmath 1.3.0:

```sh
python3 -B verify.py five.json
python3 -B calibrate.py
```

[verify.py](verify.py) takes a JSON file like [five.json](five.json). Each term is a unique bit string (all A qubits first, then all B qubits), followed by the integer real and imaginary parts of its unnormalized amplitude. Omitted amplitudes vanish. The checker normalizes the density matrices, so no square root is needed for normalization. It computes $P$ exactly and takes all $mn$ two-qubit marginals. For each, it isolates the four real eigenvalues of $\rho\tilde\rho$ with multiplicity using a rational characteristic polynomial, then rounds square roots outwards on a dyadic grid specified by **bits**. The eigenvalues are nonnegative because the product has the same characteristic polynomial as $\sqrt{\rho}\tilde\rho\sqrt{\rho}$, even at deficient rank. Subtract the three smaller upper endpoints from the largest lower endpoint and take the positive part, as in [Wootters, Eq. (10)](https://arxiv.org/pdf/quant-ph/9709029v2). Squaring and summing gives a rigorous lower bound $b$ on $y$.

The certificate must exclude **every** paired state at the actual purity. Scale the largest layer amplitude to one, covering all possible choices of maximal index. Subdivide each resulting unit face at dyadic midpoints, splitting one longest coordinate until every free interval has width at most $2^{-\mathrm{depth}}$ or the box is excluded. For lower and upper corners $l,h$, each of $R,N,S$ is coordinatewise nondecreasing. Discard a box only if

$$
R(l)>P N(h)^2,\quad R(h)<P N(l)^2,\quad\text{or}\quad 4mS(h)^2<bN(l)^2.
$$

The implementation clears the dyadic scale by homogeneity. Excluding all boxes proves $y\ge b>U_m(P)$; an unexcluded box means **inconclusive**, not existence of a paired competitor. Larger registers and fine subdivisions can be very expensive.

**Completeness of this disproof format.** A strict violation by any pure state persists near it: concurrence and purity are continuous, and $U_m$ is upper semicontinuous by compactness (pass to a convergent subsequence of normalized maximizers). Normalized Gaussian-integer vectors are dense by rational approximation and clearing denominators. For one such violating vector a sufficiently fine root enclosure gives $b>U_m(P)$. If arbitrarily fine subdivisions could leave an unexcluded box, take a convergent subsequence of their corners on a fixed maximal face. Both corners tend to the same point, with $N>0$. The failed strict tests would give both $R=PN^2$ and $4mS^2\ge bN^2$, impossible. This is a finite-certificate argument; it provides no bound on the resources needed to find a violation.

## Controls

The example is the five-qubit single-excitation state with equal amplitude moduli and some local phases. Its Schmidt weights are $2/5,3/5$. Each cross pair has concurrence $2/5$ (the two single-excitation terms give coherence of modulus $1/5$ and there is no double excitation). Hence $P=13/25$, $y=24/25=2(1-P)$, whereas a matching counts only $8/25$. The example is not a counterexample.

[calibrate.py](calibrate.py) uses the closed four-qubit solution [Dong et al., Eq. (14)](https://arxiv.org/pdf/2612.20358v1) as an independent control. At $P=1/2$ it gives $1.19<U_2(P)<1.20$ by rational bisection in the monotone parameter. The box method independently proves $U_2(1/2)<6/5$ in 2,181 visits. At three other rational parameter values the equality threshold is never strictly excluded, but adding $1/50$ suffices. Four endpoint cases and six invalid inputs are tested.

For six dense complex states, the numerical comparison uses Schmidt singular values for purity and an environment overlap matrix for each concurrence. If $B$ is the normalized coefficient matrix with two selected qubits as row index, the nonzero singular values of $B^t(Y\otimes Y)B$ are the four spin-flip square roots up to zero padding, by cyclically interchanging rectangular factors in the squared singular-value problem. All six purities and 45 pair comparisons agree at 85-digit working precision within the stated enclosures and numerical tolerance. This is a diagnostic, not part of the proof test.

## Sources and credit

The [original authors' certificate archive](https://github.com/brusedong-ux/quantum-information-research-notes/blob/995a0874bede923614ac9f919919fae69573eb49/papers/cross-system-concurrence/README.md) concerns the symmetric three-pair family, not the unrestricted problem. Checked the Commons collections and issue bodies, arXiv, OpenAlex, DataCite and public GitHub on 16 December 2026. No general resolution found; coverage can be incomplete.

Credit for the conjecture belongs to Dong, Zhang, Song, Ye and Wang. Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), Commons proposers, 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, formulation, derivations, code and writing. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
