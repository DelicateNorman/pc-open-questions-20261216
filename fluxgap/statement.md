# Can the anyon count approach five times the total quantum dimension in even-rank binary gauge theories?

### Origin

Newly posed from my own research

### Field

Topological phases — twisted Dijkgraaf–Witten gauge theories in 2+1 dimensions

### Statement

For even $n\ge4$, let $V=\mathbb F_2^n$, $Q=2^n$. Consider all twists of the finite gauge group $V$. The total quantum dimension is $Q$, whereas the number of simple anyon species (also the torus ground-state degeneracy) depends on the twist. Use the following equivalent optimization from Shen [1, §3.3].

Let $\tau:V^3\to\mathbb F_2$ be any trilinear form vanishing when two arguments agree. Put
$$
 R_x=\{y:\tau(x,y,z)=0\text{ for every }z\in V\},\qquad
 r(\tau)=\sum_{x\in V}|R_x|,\qquad m(n)=\min_\tau r(\tau).
$$
Here $r$ is the anyon count. Every such alternating form occurs: in a fixed basis one can use the cocycle with sign exponent $\sum_{i<j<k}\tau(e_i,e_j,e_k)x_i y_j z_k$.

The zero flux contributes $Q$. Each other $R_x$ contains $x$ and has even dimension, since an alternating matrix has even rank. Thus $r\ge 5Q-4$.

**Is**
$$
 \liminf_{\substack{n\to\infty\\n\ {\rm even}}}\frac{m(n)}{2^n}=5\ ?
$$
Equivalently, can the total excess $\sum_{x\ne0}(|R_x|-4)$ be $o(2^n)$ along an unbounded sequence of even dimensions? The excess is weighted by actual radical sizes, so merely bounding the fraction of exceptional fluxes need not suffice.

### Best known result

Shen [1, Propositions 3.5–3.6, Theorem 3.8, Proposition 3.10] gives the rank dictionary, parity bound, a random-form mean below $7Q$ and exact attainment of $5Q-4$ at $n=6$. Exact attainment means that the singular lines (two-spaces spanned by independent $x,y$ with $y\in R_x$) partition the nonzero vectors. Cardinali, Giuzzi and Pasini [2] study that spread question and rule it out in particular at $n=8$ and $n\equiv4\bmod 6$ over finite fields. For $3\nmid n$, the binary trace-cubic distribution in [3, Theorem 6] gives $r=6Q-8$, hence an upper bound of 6 on the liminf. We found no determination of whether the asymptotic parity bound is sharp.

We submit for review: in every even dimension $n\ge8$ the number of exceptional nonzero $x$ with $\dim R_x\ge4$ is odd, both in the full space and in every hyperplane. At least seven occur in the full space. This implies $r\ge5Q-4+84$; when $n\equiv4\bmod 6$ we obtain $r\ge5Q-4+180$. These fixed additive improvements still permit the limit in question.

### What has been tried

Counting lines across a codimension-two cut and polarizing a binary polynomial give a parity obstruction, but no positive density of defects. The rank ratio of a uniform random form converges to 7 in mean square. We also counted trace determinants for varying nonzero coefficients and coprime Frobenius steps, extending the step-one comparison in [3,4]. All have ratio tending to 6, even with the best coefficient at each size. In an $n$-dimensional linear parameter space of forms, the average over nonzero parameters is at least $6Q-8$, which does not control the minimum.

### Why it matters

At fixed $Q$ these phases have the same total quantum dimension but can have very different numbers of quasiparticle types. The question asks whether topological twisting can compress that number to the leading limit allowed by the flux sectors individually.

### How an answer can be checked

For yes, give forms or an existence proof with vanishing normalized excess along an unbounded even sequence. For no, exhibit a constant $\epsilon>0$ with $r(\tau)\ge(5+\epsilon)2^n$ for every sufficiently large even $n$ and all forms. The materials include exact binary rank and nullity checks for finite examples. A classification at finitely many dimensions cannot settle the limit.

### Sources

1. C. Shen, [Maximal Total Quantum Dimension at Bounded Rank in Dijkgraaf-Witten Theories](https://arxiv.org/pdf/2609.26914v1), September 2026, §§3.3–3.5 and §5. The linear growth scale is known; the question here asks about the leading constant.
2. I. Cardinali, L. Giuzzi and A. Pasini, [A geometric approach to alternating k-linear forms](https://arxiv.org/pdf/1601.08115v1), Problem 2.2, Theorems 1.4, 1.6 and 1.7.
3. J. Gao, H. Kan, Y. Li, J. Xu and Q. Wang, [Trace Monomial Boolean Functions with Large High-Order Nonlinearities](https://arxiv.org/pdf/2309.11229v1), Theorem 6 and Table 3, for the distribution of kernel dimensions for derivatives of the trace of the seventh power.
4. [Public proof proposal for Shen's deterministic construction question](https://github.com/the-omega-institute/trureturing/issues/22802), for the trace-determinant approach to linear growth.
5. K. Khoruzhii, P. Gelß and S. Pokutta, [Classification of Boolean Cubic Forms in Ten Variables](https://arxiv.org/pdf/2606.28473v1), Table 1 and [pinned data](https://github.com/khoruzhii/bcf10/blob/27825355eb9b8e6f1a5553b98fc063f29a8f47e1/tests/test_invariant.cpp) for an independent finite check.
