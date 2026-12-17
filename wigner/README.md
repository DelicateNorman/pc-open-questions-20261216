# Attainment of the one-mode Wigner entropy floor

[Open problem and references](statement.md). The research question is due to Van Herstraeten, Cerf and Chabaud [1]. We address the possibility of splitting in a profile representation:

1. [Block theorem, hypotheses and recombination](profiles.md).
2. [Residual trace estimate and summability](trace.md).
3. [Exclusion of a split on a line](line.md).
4. [Infinite-rank example testing the criterion](example.md).

The analytic contribution for review is the residual condition and the trace estimate that allows the use of Liang's method without a finite auxiliary dimension. The proof uses the midpoint profiles and phase averages in [2,3]. The condition is **not** known to hold in general. The example satisfies the structural and summability requirements but is not a minimizing example.

## Checks

Use Python 3.12.3, with assertions enabled. From this directory:

~~~sh
python verify.py
python -m pip install numpy==2.5.5 scipy==1.18.1
python controls.py
~~~

The first script uses only rational arithmetic. It checks four prefixes of the example, pair frequencies, midpoint repairs, charge counts, traces and the residual sum, and tests four invalid inputs. The infinite series are justified in the note. The second script uses a different five-label model with vacuum and thermal components. It compares a phase grid with momentum marginals and line integration, and integrates the residual over the plane by radial quadrature. Removing the quadratic phase, ignoring the reversed pair or dropping the plane normalization gives a discrepancy. Only quadratic phase averages in the random variables are tested; no claim about exact entropy quadrature is made. The numerical diagnostics do not replace review of the infinite-dimensional argument.

## Literature check

On 17 December 2026 UTC we checked the original arXiv version against the current PDF, [Open Quantum Problems F16](https://openquantumproblems.com/p/F16), [OpenContexts 2](https://www.open-contexts.com/problems/the-wigner-entropy-bound), arXiv searches, OpenAlex citations, Zenodo, DataCite, GitHub, Hexagon and the Commons records. OpenContexts 2 and [Problem II in the survey](https://arxiv.org/pdf/2612.13799v1) focus on the value, for which [3] reports an algorithm; the distinct existence question appears directly in [1, p. 5], [2, §7], [3, Theorem 1.2 and discussion] and F16. No resolution of unrestricted attainment was found. We have not independently certified the full preprints. See the [selected research excerpts](trace.jsonl).
