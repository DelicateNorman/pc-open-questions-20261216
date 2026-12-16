# The critical microcanonical gap

[Problem and references](statement.md) · [Restricted gap](cylinders.md) · [Uniform local limit](tilt.md) · [Research excerpts](trace.jsonl)

The prediction we ask about comes from the concluding summary of Arezzo and Scardicchio, p. 37. We give a lower bound matching the limiting trial value **on functions of a prescribed set of $o(\sqrt N)$ occupations**. It leaves the unrestricted critical question open. The main issue even in this restricted problem is that a trial function may put most of its variance in a tail where the projected metric is almost singular. The proof uses a weighted integration by parts there.

For comparison, [a separate note](condensed.md) gives an argument for review for the sharp logarithmic rate at each **fixed** energy density above two, using explicitly cited inputs from the same preprint, including its deep-cap estimate. That argument relies on a strictly positive drift margin which disappears at criticality. It does not determine a prefactor. We do not propose the separate exponent question as open.

## Checking limiting polynomial trials

From this directory run, with Python 3.12.3 and assertions enabled:

~~~sh
python3 -B verify.py trial.json
python3 -B replay.py trial.json
python3 -B controls.py
~~~

These commands need only the standard library. A certificate has the form

~~~json
[[2,-2,1],[1,3],[1,10]]
~~~

The first list gives integer coefficients of the ordinary Laguerre polynomials $L_1,\ldots,L_m$. An additive constant is irrelevant. The last two pairs give the claimed quotient and a tolerance as rational numbers with positive denominators. Both [the checker](verify.py) and [the independent replay](replay.py) require a nonconstant trial and the strict inequalities $1/4<Q<1/4+\text{tolerance}$. They return zero on success. They certify an exact **limiting one-coordinate quotient**; they cannot certify any finite-size spectral gap or an unrestricted lower bound.

Indeed, for a fixed polynomial the [one-coordinate density bound](tilt.md) allows passage to exponential measure for both squared function and squared derivative, with intrinsic metric factor tending to one. Write $L_j(x)=\sum_{i=0}^j(-1)^i\binom ji x^i/i!$. The generating function
$$
 F(t,x)=(1-t)^{-1}\exp[-tx/(1-t)]
$$
follows by summing this expansion. Integrating $F(t,x)F(s,x)$ against mean-one exponential measure gives $(1-ts)^{-1}$ near the origin, proving orthonormality. Differentiating in $x$ gives $L_j'=-\sum_{i<j} L_i$. Hence
$$
 Q=\frac{\sum_{i=1}^m(\sum_{j=i}^m a_j)^2}{\sum_{i=1}^m a_i^2}.
$$
Alternating coefficients of magnitude two except for a final magnitude one give $m/(4m-3)$. Take the size limit before increasing the degree. The [degree-20 example](trial.json) gives $20/77$, exceeding $1/4$ by $3/308<1/100$. The replay integrates monomials using factorials. [Controls](controls.py) compare 3,900 nonzero coefficient vectors of lengths one through five, seven more degrees or examples through 100, and 18 false or malformed certificates.

## Other reproducibility checks

~~~sh
python3 -B geometry.py
python3 -B moments.py
python3 -B field.py
~~~

- [Geometry](geometry.py), SymPy 1.14.0: 179 exact examples of the projected metric, including degeneracy at collapse. The alternative lift distributes the compensating mass shift equally among residual coordinates and uses the centered residual vector to correct the energy. These directions are orthogonal. It also checks symbolic derivatives in the critical proof.
- [Moments](moments.py), mpmath 1.3.0: 85-digit diagnostic comparisons at seven truncated-normal parameters, using moment recurrences and numerical differentiation. This is not interval arithmetic.
- [Field](field.py), SymPy 1.14.0: independent differentiation in free affine coordinates for the comparison note. Dropping the parameter derivative fails in all 16 examples.

These finite checks help find normalization, sign and boundary errors; the asymptotic statements require the written proofs.

## Status and attribution

On 16 December 2026 we checked the Commons collections and GitHub proposals, the original papers, indexed work and citing records via arXiv, OpenAlex, DataCite and Hexagon. Extra arXiv searches were rate limited. The [Lean statement mentioning this preprint](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/arxiv-2611.02025.lean) concerns elementary extrema at other energies. We found no resolution of the critical gap. Searches need not cover all work.

The critical prediction is due to Claudio Arezzo and Antonello Scardicchio. Commons proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, code, checks and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
