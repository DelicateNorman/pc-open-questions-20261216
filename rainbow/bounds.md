# A finite-chain reduction and a short-time crossing

These are partial results for review. They do not control the late-time slope. We use only the microscopic Hamiltonian, not hydrodynamics.

Let $L$ be even. On $2L$ spin-1/2 sites in an open segment, take $h=(X\otimes X+Y\otimes Y+3Z\otimes Z)/4$ on every bond (Pauli matrices), exchange coupling and $\hbar$ one. On the left start in adjacent copies of $b=(|01\rangle+|10\rangle)/\sqrt2$ from the cut outward; on the right start in the normalized identity. Write $S_L(t)$ for the entropy in nats of the entire left register after unitary evolution. Use an arbitrary purification of the right register by inert right ancillas. Then $S_L$ is the pure-state entropy across left versus physical right **and** ancillas. We use a product of Bell pairs for this purification. It is not an entanglement measure between the two physical halves.

## 1. Errors from the ends

Adding $I/4$ to every bond changes only a phase. The shifted bond has eigenvalues $1,1,0,-1$. Write $H_0$ for the sum of shifted bonds on either side excluding the interface bond $V$. In the interaction picture the generator is
$$
K(t)=e^{itH_0}Ve^{-itH_0}.
$$
Going to this picture does not affect the entropy. The initial states on different segments agree after padding with independent dimers and purified sites, and adding these outside registers does not affect the smaller entropy.

To compare a side of length $j$ to any longer side, keep the opposite side fixed. Include identity actions on missing sites. Let $D_j(s)$ bound the norm of the difference of the two generators at time $s\ge0$, uniformly in both longer length and length of the opposite side. The only extra bond not commuting by disjoint support with the shorter generator is the first missing one $B_j$. Subtract the Heisenberg equations and integrate in the longer frame: the difference is bounded by the integral of $\|[B_j,K_{\rm short}(u)]\|$.

For $j=1$, evolution on the opposite side commutes with $B_1$, so this commutator norm equals $\|[B_1,V]\|=\sqrt{19}/4=:c$. Indeed in the one-excitation sector the two bonds are
$$
\begin{pmatrix}-1/2&1/2&0\\1/2&-1/2&0\\0&0&1\end{pmatrix},\qquad
\begin{pmatrix}1&0&0\\0&-1/2&1/2\\0&1/2&-1/2\end{pmatrix}.
$$
The skew commutator has upper entries $-3/4,1/4,-3/4$; spin flip covers two excitations and the constant sectors contribute zero. For $j>1$ subtract the generator with that side cut down to $j-1$ inside the commutator. This gives
$$
D_1(s)\le cs,\qquad D_j(s)\le2\int_0^s D_{j-1}(u)\,du
\le c\,2^{j-1}s^j/j!.
$$
Here $D_j$ can be taken as the supremum of actual differences; intermediate lengths need not fit whole dimers because this estimate concerns only operators.

Change one side at a time and integrate the generator difference by Duhamel once more. This bounds the distance in norm of the two pure vectors in their interaction pictures and hence the trace distance (half trace norm) of their left reductions, in comparing $L$ and $L+2$, by
$$
\delta_L(t)=c\,2^L |t|^{L+1}/(L+1)! .
$$
This also applies to negative times by norm symmetry. A comparison directly with a much bigger segment would carry its dimension into the entropy estimate; instead telescope the two-site increments.

Suppose $\delta=\delta_L(t)\le1/4$ and $2|t|\le (L+2)/2$. For $m=L+2k$, $\delta_m\le\delta/4^k$ by the factorial ratio. By [Audenaert, Theorem 1](https://arxiv.org/pdf/quant-ph/0610146) converted to nats and $-(1-x)\log(1-x)\le x$,
$$
|S_{m+2}-S_m|\le x((m+2)\log 2+1-\log x),\qquad x=\delta/4^k,
$$
since the majorant increases up to this argument. Summing the geometric series and its first moment gives existence locally uniformly in time, continuity, and
$$
|S(t)-S_L(t)|\le
E_L(t)=\delta\left[\frac43((L+2)\log 2+1-\log\delta)+\frac{16}{9}\log2\right],
\qquad S(t)=\lim_{L\to\infty,\ L\ {\rm even}}S_L(t).
$$
Use zero at $t=0$. On any compact interval take $L$ sufficiently large for the two conditions at its largest absolute time. The right side then vanishes as $L$ grows.

## 2. No gap between integer and continuous time

For background see [Childs et al. on two-qubit rates](https://arxiv.org/pdf/quant-ph/0207052) and [Mariën et al., Theorem 3](https://arxiv.org/pdf/1411.0680). We include the elementary estimate used here. For a pure state in Schmidt form with probabilities $p_i$, only a Hamiltonian crossing the cut contributes to the derivative of entropy. For one product $A\otimes B$ of Hermitian unitaries, take the matrix elements in the corresponding left and right Schmidt vectors, including any spectator systems. Differentiating the reduced state and pairing $(i,j)$ with $(j,i)$ gives
$$
|S'|\le 2\sum_{i<j}\sqrt{p_i p_j}|\log(p_i/p_j)|\, |A_{ij} B_{ij}|.
$$
Indeed the diagonal derivative of the reduced state in this basis is the sum of $2\sqrt{p_i p_j}\Im(A_{ij}B_{ij})$ over $j$; the trace derivative is zero. The formula applies away from possible isolated rank changes; locally the eigenvalues of a one-parameter analytic Hermitian family can be chosen real analytic. Identically zero branches contribute zero, and isolated zeros are harmless by continuity. Alternatively the analyticity of the maximal nonzero minors gives locally constant maximal rank away from isolated points, where the trace derivative on the support suffices.

The coefficient of $|A_{ij} B_{ij}|$ divided by $p_i+p_j$ is $2u/\cosh u\le\sqrt2$, with $u=|\log(p_i/p_j)|/2$, by $\cosh u\ge1+u^2/2$. Cauchy–Schwarz on each row gives $\sum_{j\ne i}|A_{ij}B_{ij}|\le1$. Summing for the three Pauli terms gives a uniform Lipschitz constant $5\sqrt2/4$ for $S_L$ and hence for $S$. In particular $0\le S(t)\le5\sqrt2|t|/4$. For $n=\lfloor t\rfloor\ge1$, the ratios at $t$ and $n$ differ by at most $5\sqrt2/(2n)$.

## 3. A single explicit sequence

For time $n=1,2,\ldots$ choose $L=6n$ per side. Then $\delta_L(n)$ decays exponentially by $m!\ge(m/e)^m$, since $2n/(6n+1)<1/3$. In particular the shell hypotheses hold eventually and $E_L(n)\to0$. Replace the shifted full unitary by its Taylor polynomial of degree $N=128n^2$ and normalize the resulting pure vector. The trace distance of reduced states is at most
$$
\epsilon=2\frac{[(2L-1)n]^{N+1}}{(N+1)!}.
$$

This follows from the integral remainder for the exponential of a Hermitian matrix times $-i$, whose intermediate propagators have norm one, and the triangle inequality for normalization. Again the factorial wins, now with ratio bounded by $12e/128<1$. The entropy error is at most $\epsilon(L\log2+1-\log\epsilon)$ when $\epsilon\le1/4$.

With Bell purifications, unnormalized initial amplitudes can be taken to be integers, so this polynomial yields a reduced density matrix with rational real and imaginary entries. Even the final entropy evaluation can be replaced by a rational number. For that density matrix $P_n$ of dimension $d=2^L$ let
$$
 b_n=\frac1n\sum_{k=1}^{d}\frac{\operatorname{tr}[P_n(I-P_n)^k]}{k}.
$$
For $0<x\le1$, the omitted tail of $-x\log x$ is at most $(1-x)^{d+1}/(d+1)$ by geometric summation. At zero use continuity. Summing over eigenvalues costs less than one nat before division by $n$. Hence
$$
 \liminf_{t\to\infty} S(t)/t=\liminf_{n\to\infty} b_n .
$$
Thus the question is equivalent to whether there exist positive integers $m,N_0$ such that $b_n\ge3/8+1/m$ for all $n\ge N_0$. Negation requires arbitrarily late failures for **every** positive margin, not a single crossing. This is a reduction to explicit finite rational operations at each $n$, not an efficient algorithm or an effective bound on $N_0$.

## 4. Finite-time certificates

For rational $t>0$ use the same Taylor estimate with $t$ in place of $n$, an independently chosen $N$, and the shell bound. The [checker](finite.py) uses small segment lengths and characteristic polynomials to compute the entropy much more tightly than the series above.

For each right basis state use a separate column, initially the left dimer amplitude times this right vector. The common factor cancels. With $t=p/q$, write $K=2\sum(h+I/4)$; the descending Horner recurrence for the polynomial of $-ipK/(2q)$ multiplies by $-ipK$ and adds $(2q)^{N-k+1}N!/(k-1)!$ times the original vector at step $k=N,\ldots,1$. The retained common denominator is irrelevant after dividing by the trace. Reshape so only the left spins label rows and trace out physical right and the column register. Because the initial left magnetization is fixed and the Hamiltonian preserves total magnetization, the result is block diagonal in left magnetization. Each block $P+iT$ is replaced by the real matrix with block rows $(P,-T)$ and $(T,P)$, doubling every eigenvalue. FLINT isolates the roots of its exact integer characteristic polynomial with multiplicities; normalization by the trace of the original complex density is done before evaluating the logarithms in Arb. Exact zeros have zero entropy. Nonpositive or unresolved nonzero roots fail the check.

Each record in [samples.json](samples.json) is $[L,p,q,N,\text{lower},\text{upper}]$ with strict bounds on $10^6 S(t)/t$. Examples:
$$
0.374690<S(1/13)/(1/13)<0.374980,\qquad
0.376690<S(31/400)/(31/400)<0.376990.
$$
Continuity gives a crossing of $3/8$ strictly between these two times; no uniqueness or first passage is asserted. The records also show $S(1/4)>4S(1/16)$, ruling out a direct subadditivity argument for $S$. These are transient facts and do not favor either limiting rule.

[direct replay](replay.py) uses Kronecker products, a full spectral decomposition of the eight-spin Hamiltonian on the original mixture, and a sparse exponential action for twelve physical spins with an inert right register. These numerical checks are independent of the certificate calculation but are not proofs.
