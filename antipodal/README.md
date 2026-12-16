# Antipodal spectra for three-qubit unitaries

This is the eight-dimensional case of [Kang and Oh, Conjecture 4.11](https://arxiv.org/pdf/2611.37362v2). The subsequent [manuscript by Max Ma](https://github.com/giugame/qmiep-unitaries/blob/fcc740455176377b66c8f41c4eb807994668d25a/paper/main.tex) explicitly leaves it open. Below is an exact test for **negative** certificates. The included matrix is a control with a known solution, not a counterexample.

## A finite certificate if the answer is negative

For a unitary $W$ let $e_j$ be the elementary symmetric functions of its eight eigenvalues. Unitarity gives $e_{8-j}=\det(W)\overline{e_j}$ by taking complementary products. The characteristic polynomial is even precisely when $e_1=e_3=0$. Equivalently the first and third power traces must both vanish, by Newton's identities. Evenness pairs each eigenvalue with its negative, including multiplicity.

The solvable set is closed: project the compact set of solutions in $U(8)\times S_8\times(S^1)^8$ onto its first factor. In particular a counterexample would have an open neighborhood of counterexamples, hence positive Haar probability. It would also have a nearby counterexample with rational real and imaginary entries. In fact unitaries without eigenvalue $-1$ are dense by small scalar rotations. Their Cayley transforms $(I-U)(I+U)^{-1}$ are skew-Hermitian. Approximate the free entries by Gaussian rationals, respecting skew-Hermitian symmetry, and apply the inverse transform. It is continuous here and preserves Gaussian rationality.

Take such a rational candidate $U$, a common positive denominator $q$ and one row permutation $P$. Write $V=qPU$, set $z_0=1$ by global phase freedom and use seven free unit phases $z_1,\ldots,z_7$. For $r=1,3$ compute

$$
f_r(z)=q^{3-r}\sum_{|S|=r}\det(V_{S,S})\prod_{i\in S}z_i
       = q^3 e_r(\operatorname{diag}(z)PU).
$$

Use the Laurent polynomial $R=|f_1|^2+|f_3|^2$ on the torus, conjugating by conjugating coefficients and negating exponents. All coefficients are Gaussian integers. For $h=\sum h_m z^m$ define $B(h)=\sum_m(|\Re h_m|+|\Im h_m|)$. Let $C=B(R)$. If $C=0$ this order works for every phase. Otherwise a sufficient condition for this order to be impossible is

$$
B\big((C-R)^k\big)<C^k
$$

for some positive integer $k$. Indeed $R=0$ at any phase would force the left side to be at least the right side.

**Why the test eventually succeeds for every impossible order.** Set $p=1-R/C$. The triangle inequality gives $0\le p\le1$. If this order is impossible, compactness gives $\|p\|_\infty<1$. Each free exponent of $R$ is in $\{-1,0,1\}$. Thus $p^k$ has at most $(2k+1)^7$ coefficients. Cauchy–Schwarz and Parseval with normalized Haar measure give

$$
B(p^k)\le\sqrt{2(2k+1)^7}\,\|p^k\|_2
\le\sqrt{2(2k+1)^7}\,\|p\|_\infty^k\longrightarrow0 .
$$

There are finitely many orders. Consequently a negative answer is equivalent to existence of an input matrix and finite power budget that pass the test for **every** order. There is no claim of a practical uniform budget; the expansions can be enormous. An inconclusive run gives no conclusion about solvability.

## Run and check the scope

Run in this directory with Python 3.12.3 (no third-party packages):

```sh
python3 -B verify.py example.json
python3 -B calibrate.py
```

[verify.py](verify.py) takes an optional JSON path, with [example.json](example.json) as the default. The fields are **den** (the positive integer $q$), **rows** (eight rows of eight integer pairs $[a,b]$ meaning $(a+ib)/q$), and **power** (a positive integer limit). It checks the exact unitary row Gram matrix. For each row order the code checks successive powers up to the limit. It stops at the first inconclusive order. No ordering can be dropped from a positive obstruction verdict. Malformed input or resource exhaustion gives no verdict.

### A deliberately misleading ordering

The example uses $q=845$ and zero-based indices. For the displayed row order, putting $z_0=1$ gives

$$
845 e_1=260z_1+468z_2-325z_6,\qquad
845 e_3=845z_1z_2-180z_1z_6-100z_2z_6 .
$$

The first equation can vanish by strict triangle inequalities. But $845|e_3|\ge845-180-100=565$. The ratios $B((C-R)^k)/C^k$ are $1225760/1187217>1$ and $1267474825600/1409484205089<1$ at powers one and two respectively. The first estimate fails to certify; the second certifies impossibility for this order. In contrast, row order $(3,4,5,6,0,1,2,7)$ has both diagonal four-by-four blocks zero. Conjugation by $\operatorname{diag}(I_4,-I_4)$ negates the matrix, so even the identity phase choice works.

### All permutation types

[calibrate.py](calibrate.py) groups the 40,320 permutation matrices by cycle type. For this test only, keep each matrix's row order fixed and vary phases. Simultaneous row and column relabeling merely relabels the phases. Each length-$d$ cycle contributes $t^d-a$ with arbitrary unit $a$ given by its phase product. Even cycles are harmless. Equal odd lengths can be paired with opposite products. Three fixed points can supply a factor $t^3+1$ (use the three cube roots of $-1$), pairing with a three-cycle of product one.

Of 22 types, the impossible ones are exactly those with one fixed point, plus $(5,3)$ and $(5,1,1,1)$. A lone fixed point prevents trace zero. In the latter two cases just one invariant subset of size three contributes to $e_3$, giving modulus one. The code checks the factor constructions for every other type and certifies all six obstructed types using powers at most five. By counts this gives 21,456 feasible and 18,864 infeasible fixed orders. With free row permutations all permutation matrices are solvable: undo the permutation and use four pairs of opposite phases.

As an independent coefficient check, we expand $6e_3=p_1^3-3p_1p_2+2p_3$ using matrix power traces $p_j$ on the example and a dense complex rational unitary. This agrees term by term with the principal minors. The dense example is a row permutation of a Householder reflection; we also compare three phase evaluations with direct rephasing. Five malformed inputs are rejected.

## Status and credit

Checked 16 December 2026: Physics Commons, GitHub issues and public repositories, arXiv, OpenAlex and DataCite. The [authors' artifact](https://github.com/kupl/qmiep-artifact) includes numerical solvers. Ma's 2026 manuscript reports a result in dimension six and several sufficient conditions and obstructions for **fixed** orderings in eight dimensions, but no universal result in dimension eight. These scope checks are not a review of the external proof code. No public resolution located; indexing is incomplete.

Kang and Oh posed the conjecture. Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contribute equally as Commons proposers, 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, formulation, derivations, code and drafting. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to the cited sources.
