# Can a rapidly mixing local classical jump process sustain long-range conditional information in one dimension?

### Field

Nonequilibrium statistical mechanics — steady states and stochastic spin dynamics

### Statement

Gopalakrishnan [1, §§4–5] asks whether a rapidly mixing classical jump process on discrete spins can maintain long-range conditional mutual information (CMI). Resolve the following one-dimensional version.

On every sufficiently large periodic chain of $N$ sites, use the same finite alphabet $\Sigma$ and fixed finite list of continuous-time transition rules translated to all sites. Each rule reads and updates only a window of at most $R$ consecutive sites, with bounded nonnegative rates depending only on that window. There are no synchronous layers, global moves or size-dependent rates. Assume irreducibility on the rings and on sufficiently large finite intervals with the exterior frozen at any values (use the rules whose update support lies inside). Do not assume detailed balance.

Let $P_t^{(N)}$ be the Markov semigroup and $\pi_N$ its stationary law. Require constants $C,k,\gamma>0$ independent of $N$ such that
$$
\sup_x\|P_t^{(N)}(x,\cdot)-\pi_N\|_{\rm TV}\le C N^k e^{-\gamma t},\qquad t\ge0.
$$
Suppose the marginals on every fixed interval converge to a stationary spatial process $\pi$ on the line with full local support. For consecutive blocks $A,B,C'$ of lengths $a,\ell,c$ define, in nats,
$$
I_\pi(A:C'\mid B)=H_\pi(AB)+H_\pi(BC')-H_\pi(B)-H_\pi(ABC').
$$
Condition on **all** spins in $B$. Must there exist $K,\kappa>0$, allowed to depend on the chosen process, such that
$$
\sup_{a,c\ge1} I_\pi(A:C'\mid B)\le K e^{-\kappa\ell}
$$
for every $\ell\ge1$? Equivalently, construct a process satisfying the hypotheses for which this exponential bound fails, or prove that none exists.

### Best known result

Gopalakrishnan [1, October 2026] gives the local Gibbs argument for detailed balance, a shot-noise obstruction to charge hyperuniformity under a drift-correlation hypothesis, and a string-order obstruction. Appendix D proves exponential decay for a class of binary steady states with positive finite hidden transitions and active odd flips. See also Travers [2] for exponential entropy-rate convergence under path mergeability. The Gaussian and quantum constructions discussed in [1] do not give a finite-alphabet classical jump example.

Our accompanying proofs for review cover two cases. First, exponential decay holds for each stationary finite-alphabet law whose matrix of concatenation probabilities $(\pi(uv))_{u,v}$, indexed by finite words, has finite real rank. This includes arbitrary fixed finite-state hidden Markov laws, with process-dependent constants. Second, it holds for independent local clocks that overwrite whole blocks with fresh full-support marks. Already a two-site overwrite rule can have infinite rank, so the rank argument alone cannot settle the question. We found no general resolution as of 16 December 2026.

### Why it matters

A driven system may relax quickly in time but still retain information about a distant region after everything in between is observed. The question tests whether discrete local jumps forbid this form of steady-state memory without equilibrium or detailed balance [1].

### How an answer can be checked

A counterexample should give explicit rates, verify the two irreducibility conditions, stationary limit and mixing estimate, and exhibit a subexponential lower bound along unbounded buffer lengths. Conditioning on a partial readout of the buffer or computing the CMI only at fixed finite time would change the question. A proof must control arbitrary flank lengths. The attached programs check finite contractions, stationary equations and entropy calculations; the asymptotic implications require proof.

### Sources

1. S. Gopalakrishnan, [Thermodynamic cost of locally maintaining a steady state](https://arxiv.org/pdf/2610.38925v1), October 2026, §§2.2, 4–5 (especially pp. 12–13), Appendices C–D.
2. N. F. Travers, [Exponential bounds for convergence of entropy rate approximations in hidden Markov models satisfying a path-mergeability condition](https://doi.org/10.1016/j.spa.2014.07.011), Stochastic Processes and their Applications **124** (2014), [preprint](https://arxiv.org/pdf/1211.6181v2).
