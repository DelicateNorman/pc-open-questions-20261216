# Infinite-time domain-wall memory in the spin-1/2 XY ladder

[Kos and Nielsen, §§III and VI](https://arxiv.org/pdf/2612.19000v1) leave open the fate of the zero-mode weight in the thermodynamic limit. We use their nearest-neighbour XY Hamiltonian, not the circuit. There are two open legs, rungs indexed by $x=1-L,\ldots,L$, $J_\parallel=1$, $J_\perp=3$, $S^\alpha=\sigma^\alpha/2$. Start in $D$, both spins up on each rung with $x\le0$ and down on each rung with $x>0$. The spin-flip convention is easiest to check using $K=2H$: it exchanges opposite neighbours with matrix element **1** on a leg and **3** on a rung, annihilating parallel pairs.

The target is the atom at energy zero of the **infinite-volume spectral measure in this state**. A different question would be the full time-averaged squared return amplitude, to which other atoms may contribute. Neither finite-system degeneracy nor a long-lived finite-time lower bound answers this question.

## Why the limit is defined

Let $\nu_L$ be the spectral probability measure of $K$ in $D$. Changing the sign of both transverse spin operators on one checkerboard sublattice reverses $K$ and preserves $D$ up to phase. Thus $\nu_L$ is symmetric. Its even moments $m_j=\|K^jD\|^2$ stabilize for $L\ge j$: after $j$ moves, all changed sites are in rungs $1-j$ through $j$. The first move must be across the wall; a new change can extend the affected interval by at most one rung in either direction per subsequent step. The power vector up to step $j$ is therefore independent of all further sites, with the polarized background understood.

After $i$ moves at most $2i$ sites differ from the background. Every active bond either crossed the original wall or touches a changed site, so there are at most $2+6i$ choices of weight at most 3. Consequently $\|K^jD\|\le\|K^jD\|_1\le18^j j!$, even before stabilization. This gives a uniform bound on $\int\cosh(aE)\,d\nu_L(E)$ for $0<a<1/18$, by its power series and $(j!)^2\le(2j)!$. Thus the measures are tight, all moments pass to subsequential limits, and the moment generating function is analytic in a strip about the imaginary axis. Agreement of moments forces agreement there by analytic continuation, hence equality of the measures by Fourier uniqueness. Write $\nu$ for the unique weak limit.

For every $T>0$, put $s=T^2/4$. Then

$$
G(T)=\lim_{L\to\infty}\langle D,(1+sK^2)^{-1}D\rangle
=\int\frac{d\nu(E)}{1+sE^2},\qquad
w=\lim_{T\to\infty}G(T)=\nu(\{0\}).
$$

The first step uses bounded continuity and the second dominated convergence. Do not take the finite-volume zero projection first.

## Exact moments and bounds

Let $M_d=(m_{i+j})_{0\le i,j\le d}$. With $z=E^2$ and $\rho$ the induced law,

$$
U_d=\min_{\deg p\le d,\ p(0)=1}\int |p(z)|^2d\rho(z)
=1/(M_d^{-1})_{00},\qquad U_d\downarrow w.
$$

For each $j$, moving a single up spin $2j$ rungs to the right along one leg produces a basis state in $K^{2j}D$ absent at all lower powers: the rightmost changed rung cannot reach that far earlier. Matrix elements are nonnegative. This proves strict positivity of every finite Gram matrix by taking a large enough ladder. Quadratic minimization gives the formula. Each polynomial costs at least the atom. For the reverse limit, polynomials are dense in $L^2(\nu+\delta_0)$: for any orthogonal function the finite signed or complex measure it defines has a strip of exponential integrability by Cauchy–Schwarz, hence its transform vanishes by the same analytic argument. Approximate the indicator of zero, symmetrize to even polynomials and divide by their values at zero (which converge to one). These are polynomials in $z$ with cost approaching $w$.

For $i=0,1$, define $v_i=(m_{i+j})_{j=0}^d$ and $A_i=(m_{i+j+k}+s m_{i+j+k+1})_{j,k=0}^d$. Then

$$
v_0^t A_0^{-1} v_0\ \le G(T)\le\ 1-s v_1^t A_1^{-1}v_1.
$$

These are Cauchy–Schwarz lower bounds on $\int z^i/(1+sz)\,d\rho$ optimized over polynomial test vectors, using $1-G(T)=s\int z/(1+sz)\,d\rho$. Both matrices are positive definite by infinite support. [verify.py](verify.py) implements the quadratic forms with rational elimination and outward rounding. The first moments are $1,2,84,4152,234096,14783040$ and $U_{10}<0.9408902161$. The first two squared hopping coefficients in the original $H$ convention are $1/2,10$, agreeing with [§VI D](https://arxiv.org/pdf/2612.19000v1). A second computation with monic orthogonal polynomials and continued fractions agreed exactly with ten atom upper bounds and fifty pairs of finite-time estimates.

## Finite-support certificates

For any real nonzero trial vector $f$ and any $g$ supported near the wall, in finite volume,

$$
\frac{|\langle D,f\rangle|^2}{\|f\|^2+s\|Kf\|^2}
\ \le\ G_L(T)\ \le\
\|D-Kg\|^2+\|g\|^2/s.
$$

Here $G_L$ denotes the same resolvent before taking the size limit. The lower bound is weighted Cauchy–Schwarz, as in [Kos and Nielsen, Eq. (42)](https://arxiv.org/pdf/2612.19000v1). For the upper bound minimize the right side in each eigendirection of $K$: minimizing $|a-Eb|^2+|b|^2/s$ gives $|a|^2/(1+sE^2)$. If all outgoing hops are included, the costs stabilize with volume. Passing first to infinite size and then to infinite time gives $w\le\|D-Kg\|^2$. This argument needs no assumption of a gap or of convergence of finite-volume zero projections.

[replay.py](replay.py) takes [witness.json](witness.json) as input. The integer vectors are ordered by sorted tuples of defect labels $2x+y$ with $y=0,1$ the leg. The odd vector for $g$ uses configurations reachable in 11 moves (2,222 entries), divided by the recorded scale. The five vectors for $f$ use 12 moves (3,620 entries); their scales cancel. The verifier rebuilds both lists using positive integer amplitudes, evaluates every move by scanning all bonds on 26 rungs, and checks that both outer rungs have no defect on the input. Thus no active bond is missed at the ends. The search in [trials.py](trials.py) instead generates neighbours directly from defect sets, solves sparse real least-squares normal equations and rounds trial vectors to integers. The bounds require no accuracy assumption on the solves.

The stored odd vector gives

$$
w\le\frac{284290350151752811048713}{302231454903657293676544}<0.94063787.
$$

| $T$ | Certified strict lower bound on $G(T)$ from the stored even vector |
|---:|---:|
| 1 | 0.94862666 |
| 10 | 0.93975947 |
| 100 | 0.90601628 |
| 1,000 | 0.79455209 |
| 1,000,000 | 0.00014669 |

The large-time bounds here are intentionally small-instance checks. They do not reproduce the much larger matrix-product states of [§VI E and Appendix G, Table I](https://arxiv.org/pdf/2612.19000v1), which give much stronger reported finite-time lower bounds. In particular the paper reports $G(10^6)\ge0.17$. The lower bounds obtained from these fixed trial states vanish as $T$ increases.

As a boundary control let $K_b$ keep only the central four sites. The vector $40D-K_b^2D$ has squared residual zero for $K_b$, but **160** for the full $K$. Ignoring outgoing hops would give a spurious exact zero mode. The replay also rejects five bad or insufficient certificates. An independent bond scan verified all 21 even moments through order 40; the last power vector has 102,487 configurations.

## Reproduction and status

Run with Python 3.12.3, standard library only:

```sh
python3 -B verify.py
python3 -B replay.py
```

To try a new certificate with the same supports and targets, supply a JSON path to the replay. To regenerate candidate coefficients run `python3 -B trials.py` in a copy (NumPy 2.5.5, SciPy 1.18.1); this overwrites the witness file. Floating point search results can differ. Use the pinned file to reproduce the exact fraction.

[The earlier paper by Kos, Wild and Nielsen](https://arxiv.org/pdf/2604.15510v2) studies symmetry-protected modes and the initial evidence for localization. The [later paper by Kos and Nielsen](https://arxiv.org/pdf/2612.19000v1) reports departures from the early power law at larger Krylov depth. Its abstract and §VI E explicitly leave infinite-time survival open. Searches on 16 December 2026 covered Commons, GitHub proposals and READMEs, arXiv, OpenAlex including citations, and DataCite. No matching resolution found. Search coverage is limited.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) are the Commons proposers, 50% each for supervision and computational resources. The physical question belongs to the cited researchers. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code and writing. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
