# Haar gates with one fixed intragate outcome

Partial results submitted for review, inspired by the conjecture of [Matsuo and Ohzeki, §§II and VI, Appendix E](https://arxiv.org/pdf/2612.12874v1). The schedule, end conditions and choice of the second Rényi entropy specify our finite-size formulation. These arguments do **not** decide the conjectured scaling for the ordinary mean.

For even length $L$, use the open alternating strip with $2L$ layers starting on odd bonds. Each gate is $V(I_D\otimes|0\rangle\langle0|)U$ with independent Haar factors of dimension $D^2$. Start in the all-zero product. For the unnormalized output $\Psi$ put $N=\|\Psi\|^2$, and let $P_A$ be the **normalized** purity of its left half. Write $R=N^2P_A$.

| Quantity | $D=2$ | $D=3$ |
|---|---|---|
| $S_D(L)=\mathbb E[-\log P_A]$ | boundedness open | positive lower density open |
| $F_D(L)=-\log(\mathbb E R/\mathbb E N^2)$ | $\le73\log 2$ | $\Theta(L)$ |
| log Schmidt rank, almost surely | $(\lfloor L/4\rfloor+1)\log 2$ | $(\lfloor L/4\rfloor+1)\log 3$ |

* [Exact two-copy Haar calculation](haar.md): the two inverse Gram matrices produce a positive anisotropic Ising model for this observable. The [qubit estimate](paths.md) is a direct path sum. The [qutrit estimate](dual.md) uses the finite dual graph, strict subcriticality of its triangular bulk and a boundary correlation bound.
* [Unweighted results](ordinary.md): rank, entropy bounds and exact two-qubit entropy. Even where the norm and direction are independent the two averages differ.
* [Finite moment procedure](moments.md): approximate the actual mean by positive partial sums with a proved error bound. The required orders for the general bound are impractically large. The two-copy result does not justify a continuation to zero replicas.

## Reproduction

With Python 3.12.3, run in this directory, with assertions enabled:

    python -B check.py sample.json
    python -B controls.py
    python -B exact.py
    python -B geometry.py
    python -B states.py
    python -B replicas.py

Only the last two require extra packages: NumPy 2.5.5 and python-flint 0.9.0 respectively. No external data is needed. The final command can take tens of seconds.

* [check.py](check.py) accepts only the five integer fields in [sample.json](sample.json). Give D=2 or 3, L even in 2–10, the claimed generic Schmidt rank and the **reduced** positive fraction Q_num/Q_den for the weighted purity, not its negative logarithm. The schedule is fixed to 2L layers. The checker recomputes both diagnostics exactly and gives no verdict on entropy scaling. [controls.py](controls.py) writes the sample; five accepted and 23 rejected cases include wrong rank, a Gaussian bridge, dropped idle wires, omitting the last layer and a ratio perturbation of 10⁻⁵⁰.
* [exact.py](exact.py) compares a backward two-copy evolution in the symmetric and antisymmetric sectors against integer partition sums on the primal and dual graphs from [strip.py](strip.py). All 32 tests agreed. At L=4 and one layer the two dual points coincide: an initial pinning implementation gave 0 instead of 1 there, corrected to the exact self-correlation. Among 24 controls each, dropping idle wires was detected eight times and a Gaussian replacement twelve times.
* [geometry.py](geometry.py) checks the dual parity basis, edge types, cut length by independent max flow and exact phase margins for the relevant models. Strip checks cover all even sizes from 2 to 80.
* [states.py](states.py) compares explicit gate operations with separate normalization to raw projected-block contractions, then singular values to reduced density purities. Eighty sampled Haar circuits passed. These floating-point examples are diagnostics only. Independent quadrature at L=D=2 gives 0.23746299346 for the ordinary mean versus 0.22314355131 for the weighted log ratio.

* [replicas.py](replicas.py) computes second and fourth copy moments exactly for eight small systems. It checks a dependent permutation family, the two-copy calculation, the product of beta moments and the variance of purity for two sites. At L=4, T=8 the order-two partial sum is far from giving a tight enclosure; the remainder factor is already close to one.

The comparison literature and problem credits are listed in the issue and proof notes, including the nonuniform planar Ising theorem and the equal-capacity tensor routing argument. [Research record](trace.jsonl): selected redacted tool excerpts with timestamps and descriptions. Prepared for Physics Commons by Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions. Text and data CC BY 4.0; code Apache-2.0.
