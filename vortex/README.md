# Counting negative directions of a multiply wound vortex

[Problem and references](statement.md) · [Effective bound for all n ≥ 64](bound.md) · [Asymptotic coefficient](limit.md) · [Selected tool excerpts](trace.jsonl)

We address the upper-bound conjecture stated after Theorem 1.2 by del Pino, Liu, Musso, Wei and Yang. We do not claim a proof for every degree. The two notes can be checked separately. Both use the classical standard vortex profile and its monotonicity as in §1 of that paper. The bound also uses the Dirichlet disk theorem of Filonov et al.; the limit uses the ordinary Weyl law instead.

## Reproduction

Run with Python 3.12.3, assertions enabled. The first two programs need only the standard library:

~~~sh
python3 -B verify.py
python3 -B replay.py
python3 -B controls.py
~~~

- [verify.py](verify.py) checks the profile polynomial, generates rational partitions for degrees 64–319 and proves a common estimate from degree 320 on. The last check bounds the normalized index **plus** the reciprocal degree by 0.986662.
- [replay.py](replay.py) checks the 97,792 proposed block partitions with determinant tests and a different estimate for the logarithm. It also rejects eight invalid certificates, including an undercount, an overlong step and a premature stop. For example at degree 64 the common upper estimate is 20078/5, below 4032. This estimates the index; it is not an index measurement.
- [controls.py](controls.py) uses SymPy 1.14.0, python-flint 0.9.0 and SciPy 1.18.1. It differentiates the barrier in the scaled radius, checks the polynomial independently by root counting, verifies the infinite tail with a second mesh and profile parameter (bound below 0.969), and checks the limit by quadrature. The numerical integral is a diagnostic only.

Two edge cases matter. The harmonic of angular momentum zero at m = n is included in the disk count. On the exterior, imposing both traces without budgeting both would be invalid. The estimate uses just the phase trace, keeping the other component's full potential. See §§1–3 of the effective bound for the functional-analytic steps; the programs do not replace them.

## Literature and scope

As of 16 December 2026 we checked the Commons collections, public proposal threads, arXiv, OpenAlex (including citing records), DataCite and GitHub. The critical-coupling Abelian Higgs task is different. We distinguished the full Morse index from reflection-restricted indices, nondegeneracy, and the corresponding questions for a magnetic model. Negative searches are limited by indexing. No validation of the full Rens certificates is claimed or used here.

The conjecture is due to the authors of [reference 1](statement.md). Commons proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with literature search, derivations, programming, checks and drafting. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
